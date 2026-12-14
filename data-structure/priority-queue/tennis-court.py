# 输入是一组 booking，每个有 id、start_time、finish_time。

# (a) 给每个 booking 分配一个 court。同一个 court 同一时间只能有一个 booking。court 数量不限，但要用最少的 court。
# (b) 每个 booking 结束后，court 需要固定的 X 时间做 maintenance，之后才能再被预订。
# (c) 规则改变：court 不是每次用完都 maintenance。它累计使用满 X 时间后，才需要 maintenance。
from heapq import heappush, heappop

def assign_courts(bookings):
    courts = []  # (available_at, court_id)
    assignments = {}
    court_count = 0

    for booking_id, start, finish in sorted(bookings, key=lambda b: b[1]):
        if courts and courts[0][0] <= start:
            _, court_id = heappop(courts)
        else:
            court_count += 1
            court_id = court_count

        assignments[booking_id] = court_id
        heappush(courts, (finish, court_id))

    return assignments

assert assign_courts([
    ("A", 0, 4), ("B", 1, 3), ("C", 3, 5),
]) == {"A": 1, "B": 2, "C": 2}

def assign_courts_with_maintenance(bookings, maintenance_time):
    courts = []  # (available_at, court_id)
    assignments = {}
    court_count = 0

    for booking_id, start, finish in sorted(bookings, key=lambda b: b[1]):
        if courts and courts[0][0] <= start:
            _, court_id = heappop(courts)
        else:
            court_count += 1
            court_id = court_count

        assignments[booking_id] = court_id
        heappush(courts, (finish + maintenance_time, court_id))

    return assignments


assert assign_courts_with_maintenance([
    ("A", 0, 4), ("B", 4, 5), ("C", 6, 7),
], maintenance_time=2) == {"A": 1, "B": 2, "C": 1}


def assign_courts_with_usage_threshold(bookings, threshold, maintenance_time):
    ordered = sorted(bookings, key=lambda b: b[1])
    courts = []  # (available_at, used_since_maintenance)
    assignments = {}

    # 每个 booking 独占一个 court，一定是可行的初始解。
    best = {
        booking_id: index + 1
        for index, (booking_id, _, _) in enumerate(ordered)
    }
    best_count = len(ordered)

    def search(index):
        nonlocal best, best_count

        if len(courts) >= best_count:
            return

        if index == len(ordered):
            best = assignments.copy()
            best_count = len(courts)
            return

        booking_id, start, finish = ordered[index]
        duration = finish - start
        tried_states = set()

        def state_after_booking(previous_usage):
            usage = previous_usage + duration
            if usage >= threshold:
                return finish + maintenance_time, 0
            return finish, usage

        for court_index, state in enumerate(courts):
            available_at, previous_usage = state
            if available_at > start or state in tried_states:
                continue

            tried_states.add(state)
            courts[court_index] = state_after_booking(previous_usage)
            assignments[booking_id] = court_index + 1

            search(index + 1)

            courts[court_index] = state
            del assignments[booking_id]

        courts.append(state_after_booking(0))
        assignments[booking_id] = len(courts)

        search(index + 1)

        courts.pop()
        del assignments[booking_id]

    search(0)
    return best

def assign_courts_c(bookings, X, Y):
    bookings = sorted(bookings, key=lambda b: b[1])

    courts = []       # (available_time, usage)
    assignment = {}
    best = None

    def dfs(index):
        nonlocal best

        # Pruning: 已经不可能得到更优解
        if best is not None and len(courts) >= best[0]:
            return

        # 所有 booking 分配完毕
        if index == len(bookings):
            best = (len(courts), assignment.copy())
            return

        booking_id, start, finish = bookings[index]
        duration = finish - start

        # 尝试所有已有 court，以及一个新 court
        for i in range(len(courts) + 1):
            is_new = i == len(courts)

            if is_new:
                courts.append((start, 0))

            available, usage = courts[i]

            if available > start:
                continue

            # 1. Choose
            if usage + duration >= X:
                courts[i] = (finish + Y, 0)
            else:
                courts[i] = (finish, usage + duration)

            assignment[booking_id] = i + 1

            # 2. Explore
            dfs(index + 1)

            # 3. Undo
            if is_new:
                courts.pop()
            else:
                courts[i] = (available, usage)

            del assignment[booking_id]

    dfs(0)
    return best

result = assign_courts_with_usage_threshold([
    ("A", 0, 3), ("B", 3, 6), ("C", 6, 7), ("D", 7, 10),
], threshold=6, maintenance_time=4)

assert result["A"] == result["B"]
assert result["C"] == result["D"]
assert len(set(result.values())) == 2
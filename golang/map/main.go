package main

import (
	"fmt"
)

func main() {
	// colors := map[string]string{
	// 	"red":  "#FF0000",
	// 	"ruby": "#E0115F",
	// }

	// var colors map[string]string

	colors := make(map[string]string)
	colors["white"] = "#ffffff"
	colors["red"] = "#FF0000"
	fmt.Println(colors)
	delete(colors, "red")
	fmt.Println(colors)
}

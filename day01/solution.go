package main

import (
	"cmp"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

type entry struct {
	value int
	count int
}

func parseNums(fields []string) ([]int, error) {
	nums := make([]int, 0, len(fields))
	for i, field := range fields {
		n, err := strconv.Atoi(field)
		if err != nil {
			return nil, fmt.Errorf("parsing value %d (%q): %w", i+1, field, err)
		}
		nums = append(nums, n)
	}
	return nums, nil
}

func parseInputFile(filename string) ([]int, error) {
	data, err := os.ReadFile(filename)
	if err != nil {
		return nil, fmt.Errorf("reading %s: %w", filename, err)
	}
	return parseNums(strings.Fields(string(data)))
}

func sortedCounts(nums []int) []entry {
	counts := make(map[int]int)
	for _, n := range nums {
		counts[n]++
	}

	entries := make([]entry, 0, len(counts))
	for k, v := range counts {
		entries = append(entries, entry{value: k, count: v})
	}

	slices.SortFunc(entries, func(a, b entry) int {
		return cmp.Compare(b.count, a.count)
	})
	return entries
}

func partOne(entries []entry) int {
	topThree := entries[:3]
	product := 1
	for _, v := range topThree {
		product *= v.value
	}
	return product
}

func partTwo(entries []entry) int {
	bottomThree := entries[len(entries)-3:]
	product := 1
	for _, v := range bottomThree {
		product *= v.value
	}
	return product
}

func main() {
	nums, err := parseInputFile("input.txt")
	if err != nil {
		fmt.Fprintln(os.Stderr, "error:", err)
		os.Exit(1)
	}

	entries := sortedCounts(nums)
	if len(entries) < 3 {
		fmt.Fprintln(os.Stderr, "error: need at least 3 distinct values")
		os.Exit(1)
	}

	fmt.Printf("Part 1: %d\n", partOne(entries))
	fmt.Printf("Part 2: %d\n", partTwo(entries))
}

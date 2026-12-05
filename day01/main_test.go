package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"io/fs"
	"os"
	"sync/atomic"
	"testing"
)

var ran, skipped atomic.Int32

// track records at the end of the test whether it ran or was skipped.
// Call it first in every test.
func track(t *testing.T) {
	t.Helper()
	t.Cleanup(func() {
		if t.Skipped() {
			skipped.Add(1)
		} else {
			ran.Add(1)
		}
	})
}

func TestMain(m *testing.M) {
	code := m.Run()
	if code == 0 && ran.Load() == 0 && skipped.Load() > 0 {
		fmt.Fprintln(os.Stderr,
			"WARNING: every test was skipped. Add input.txt, examples.json and answers.json (see README).")
		if os.Getenv("STRICT_TESTS") != "" {
			code = 1
		}
	}
	os.Exit(code)
}

type example struct {
	Values  []string `json:"values"`
	PartOne int      `json:"part_one"`
	PartTwo int      `json:"part_two"`
}

type testData struct {
	Examples      []example `json:"examples"`
	PartOneAnswer int       `json:"part_one_answer"`
	PartTwoAnswer int       `json:"part_two_answer"`
}

func loadExampleData(t *testing.T) testData {
	t.Helper()
	raw, err := os.ReadFile("testdata/examples.json")
	if errors.Is(err, fs.ErrNotExist) {
		t.Skip("examples.json missing")
	}
	if err != nil {
		t.Fatal(err)
	}
	var data testData
	if err := json.Unmarshal(raw, &data); err != nil {
		t.Fatal(err)
	}
	return data
}

func loadAnswerData(t *testing.T) testData {
	t.Helper()
	raw, err := os.ReadFile("testdata/answers.json")
	if errors.Is(err, fs.ErrNotExist) {
		t.Skip("answers.json missing")
	}
	if err != nil {
		t.Fatal(err)
	}
	var data testData
	if err := json.Unmarshal(raw, &data); err != nil {
		t.Fatal(err)
	}
	return data
}

func loadInput(t *testing.T) []int {
	t.Helper()
	input, err := parseInputFile("testdata/input.txt")
	if errors.Is(err, fs.ErrNotExist) {
		t.Skip("input.txt missing")
	}
	if err != nil {
		t.Fatal(err)
	}
	return input
}

func TestExamples(t *testing.T) {
	track(t)
	data := loadExampleData(t)
	for i, ex := range data.Examples {
		nums, err := parseNums(ex.Values)
		if err != nil {
			t.Fatalf("example %d: %v", i, err)
		}
		entries := sortedCounts(nums)

		if got := partOne(entries); got != ex.PartOne {
			t.Errorf("example %d part one: got %d; want %d", i, got, ex.PartOne)
		}
		if got := partTwo(entries); got != ex.PartTwo {
			t.Errorf("example %d part two: got %d; want %d", i, got, ex.PartTwo)
		}
	}
}

func TestRealInput(t *testing.T) {
	track(t)
	input := loadInput(t)
	answers := loadAnswerData(t)
	entries := sortedCounts(input)

	if got := partOne(entries); got != answers.PartOneAnswer {
		t.Errorf("part one: got %d; want %d", got, answers.PartOneAnswer)
	}
	if got := partTwo(entries); got != answers.PartTwoAnswer {
		t.Errorf("part two: got %d; want %d", got, answers.PartTwoAnswer)
	}
}

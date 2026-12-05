package main

import (
	"encoding/json"
	"errors"
	"io/fs"
	"os"
	"testing"
)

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

func loadTestData(t *testing.T) testData {
	t.Helper()
	raw, err := os.ReadFile("testdata.json")
	if errors.Is(err, fs.ErrNotExist) {
		t.Skip("testdata.json missing")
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
	raw, err := os.ReadFile("answers.json")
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

func TestExamples(t *testing.T) {
	data := loadTestData(t)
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
	answers := loadAnswerData(t)
	nums, err := parseInputFile("input.txt")
	if errors.Is(err, fs.ErrNotExist) {
		t.Skip("input.txt missing")
	}
	if err != nil {
		t.Fatal(err)
	}
	entries := sortedCounts(nums)

	if got := partOne(entries); got != answers.PartOneAnswer {
		t.Errorf("part one: got %d; want %d", got, answers.PartOneAnswer)
	}
	if got := partTwo(entries); got != answers.PartTwoAnswer {
		t.Errorf("part two: got %d; want %d", got, answers.PartTwoAnswer)
	}
}

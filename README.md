My solutions to the 2026 Advent of Code. All solutions were completed first without AI assistance before being refined with Claude.

Advent of Code asks users not to redistribute puzzle text or inputs. As such, actual inputs and test cases derived from puzzle text are stored in files not tracked by git.

## Input
All solutions expect the input to be in a file named `input.txt` in the `testdata` folder of the day. Tests additionally expect `answers.json`. `answers-template.json` has been provided to show the structure of `answers.json`.

## Examples
All solutions expect examples to be in a file named `examples.json` in the `testdata` folder. Templates have been provided named `example-template.json` to show the structure of `example.json` for reference if you want to transcribe test cases from the puzzle text. Example tests are skipped when `examples.json` is missing.

```sh
cp testdata.json.template testdata.json
```

## Requirements
- Developed on Python 3.14
- Developed on Go 1.27.4

## Running
Requires `input.txt` (see [Input](#input)). Tests also require `testdata.json` (see [Test Data](#test-data)).

```sh
# From the repo root
python3 -m unittest discover -s day01 -v   # test the Python solution
python3 day01/solution.py                  # run the Python solution

# From a day folder
cd day01
python3 -m unittest -v                     # test the Python solution
python3 solution.py                        # run the Python solution

go test -v                                 # test the Go solution (day01 only)
go run .                                   # run the Go solution (day01 only)

# Run all tests (currently only Python tests)
chmod +x ./run_all_tests.sh
./run_all_tests.sh
```
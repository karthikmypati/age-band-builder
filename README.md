# Age Band Builder

Convert nonnegative integer ages to counts by inclusive lower bounds. Null ages are counted separately, and the first bound must be zero.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "bounds": [
    0,
    18,
    65
  ],
  "ages": [
    17,
    18,
    22,
    80,
    null
  ]
}
~~~

## Expected output

~~~json
{
  "0-17": 1,
  "18-64": 2,
  "65+": 1,
  "unknown": 1
}
~~~

## Second case

For this input

~~~json
{
  "bounds": [
    0
  ],
  "ages": [
    0,
    3
  ]
}
~~~

the result is

~~~json
{
  "0+": 2,
  "unknown": 0
}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.

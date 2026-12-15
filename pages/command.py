| -----------------------------------| ---------------------------------------------------------- |
Command                              | Description                                                |
| -----------------------------------| ---------------------------------------------------------- |
| pytest                             | Run all tests in the current directory and subdirectories. |
| pytest test_file.py                | Run all tests in a specific file.                          |
| pytest test_file.py::test_function | Run a single test function.                                |
| pytest test_file.py::TestClass     | Run all tests in a specific test class.                    |
| pytest -v                          | Verbose output (shows each test name).                     |
| pytest -q                          | Quiet output (minimal information).                        |
| pytest -x                          | Stop after the first failure.                              |
| pytest --maxfail=3                 | Stop after 3 failures.                                     |
| pytest -k "login"                  | Run tests whose names match the keyword login.             |
| pytest -m smoke                    | Run tests with the smoke marker.                           |
| pytest --collect-only              | Show which tests will be collected without running them.   |
| pytest -s                          | Display print() statements in the output.                  |
| pytest --tb=short                  | Show shorter tracebacks on failures.                       |
| pytest --tb=no                     | Hide tracebacks.                                           |
| pytest --lf                        | Run only the tests that failed in the previous run.        |
| pytest --ff                        | Run previously failed tests first.                         |
| pytest --durations=10              | Show the 10 slowest tests.                                 |
| pytest --disable-warnings          | Suppress warning messages.                                 |
| pytest --capture=no                | Disable output capturing (same effect as -s).              |
| pytest -vv                         | Extra verbose output.                 
| pytest  --html=report.html --self-contained-html  | To generate HTML report of the test execution. |
#!/bin/bash
exec docker run --rm -m 8g -v "$PWD":/w -w /w openroad/orfs:asap7lock bash tools/diecomp/constructs/sdccheck/run.sh


Setup interview dirs · SH
Copy

#!/bin/bash

# Define the problems for each chapter
declare -A chapters=(
    [4]="3 8 11"
    [5]="2 5 9 17"
    [6]="5 6 7 8"
    [7]="4 7 10"
    [8]="2 3 7 8"
    [9]="2 11 12"
    [10]="3 5"
    [11]="3 5 9 10"
    [12]="1 4 5 6"
    [13]="5 7 10"
    [14]="4 5 8"
    [15]="3 4 9"
    [16]="3 5 6 7"
    [17]="5 7"
    [18]="2 3"
    [19]="8 9"
    [20]="1 16"
)

# Create directories
for chapter in "${!chapters[@]}"; do
    chapter_dir="Chapter_$chapter"
    mkdir -p "$chapter_dir"
    echo "Created $chapter_dir"
    
    for problem in ${chapters[$chapter]}; do
        problem_dir="$chapter_dir/P$chapter-$problem"
        mkdir -p "$problem_dir/tests"
        echo "  Created $problem_dir with tests/"
    done
done

echo "Done! Directory structure created."
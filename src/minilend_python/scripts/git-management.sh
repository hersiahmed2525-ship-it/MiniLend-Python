#!/bin/bash
set -e

# --- Helper function ---
process_branch () {
    BRANCH=$1
    FILE=$2
    MESSAGE=$3

    echo "🔀 Switching to branch: $BRANCH"
    git switch "$BRANCH" 2>/dev/null || git switch -c "$BRANCH"

    echo "📁 Adding file: $FILE"
    git add "$FILE"

    echo "💬 Committing..."
    git commit -m "$MESSAGE"

    echo "⬅️ Switching back to main..."
    git switch main

    echo "🔗 Merging $BRANCH into main..."
    git merge "$BRANCH"

    echo "🗑️ Deleting branch: $BRANCH"
    git branch -d "$BRANCH"

    echo "🚀 Pushing to remote..."
    git push

    echo "✅ Completed: $BRANCH"
    echo "----------------------------------------"
}

# --- Tasks ---

process_branch "category" \
    "src/minilend_python/models/item.py" \
    "Established: One-to-many relationship r(category, items)"

process_branch "item" \
    "src/minilend_python/models/lending_record.py" \
    "Established: One-to-many relationship r(item, category); protected value of the item"

process_branch "lend-record" \
    "src/minilend_python/models/lending_record.py" \
    "Established: One-to-many relationship r(person, item)"

process_branch "item" \
    "src/minilend_python/models/person.py" \
    "Established: One-to-many relationship r(person, item); secured the name of the person"
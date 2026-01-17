# Course Data JSON Structure

## Core Architecture

The JSON file is a **flat dictionary** where:
- **Keys**: Course codes (e.g., "CS 115", "MATH 135")
- **Values**: Course objects containing metadata and reviews

## Structure Overview

```
{
  "CS 115": {
    "course_title": "Introduction to Computer Science 1",
    "num_ratings": "2111",
    "useful": "21%",
    "easy": "10%",
    "liked": "23%",
    "reviews": [
      {
        "review_text": "go to office hours and practice",
        "course_rating": "liked course"
      },
      ...
    ]
  },
  ...
}
```

## Data Statistics

- **Total Courses**: 8,479
- **Total Reviews**: 14,838
- **Rating Distribution**:
  - "liked course": 9,786 (66%)
  - "disliked course": 4,830 (33%)
  - `null`: 222 (1.5%) - skip these

## Field Descriptions

### Course Level Fields:
- `course_title` (string): Full course name
- `num_ratings` (string): Total number of ratings
- `useful` (string): Percentage who found it useful
- `easy` (string): Percentage who found it easy
- `liked` (string): Percentage who liked it
- `reviews` (array): List of review objects

### Review Level Fields:
- `review_text` (string): The actual review text
- `course_rating` (string): Either "liked course" or "disliked course" (or null)

## Usage Notes

- Course codes are unique keys
- Each course can have 0+ reviews
- Reviews with `course_rating: null` should be filtered out
- Rating values map to:
  - "liked course" → "Good"
  - "disliked course" → "Bad"

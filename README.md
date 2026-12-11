# query-engine

A small relational query engine I'm building from scratch in Python to learn how databases work inside.

## What it does

- **Storage:** rows are encoded into fixed-size slotted pages on disk
- **Execution:** iterator (Volcano) model, where each operator pulls rows from its child with `next()`
- **Operators:** scan, insert, sort, limit, aggregate
- **Joins:** nested loop, hash join, sort-merge join

## Run the tests

```sh
cd relational-databases-course
python -m unittest
```

The aggregate test uses the [MovieLens 20M dataset](https://grouplens.org/datasets/movielens/20m/).
Put `movies.csv` and `ratings.csv` in `relational-databases-course/data/`.

## Next

- B-tree index (in progress on the `btree` branch)

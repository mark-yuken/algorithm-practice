# Algorithm Practice

A log of my algorithm practice in Python, mostly LeetCode problems, grouped by topic. The files date from October 2025 to May 2026.

这是我用 Python 做算法题的学习记录，以 LeetCode 为主，按专题整理。代码里的注释大多是中文。

## Contents

| Folder | Topic | Files | Of which in `attempts/` |
|---|---|---:|---:|
| [`01_two_pointers_sliding_window/`](01_two_pointers_sliding_window) | Two pointers and sliding window | 9 | – |
| [`02_strings/`](02_strings) | Strings | 4 | – |
| [`03_backtracking/`](03_backtracking) | Backtracking | 19 | 3 |
| [`04_trees/`](04_trees) | Binary trees and BSTs | 32 | 2 |
| [`05_graphs/`](05_graphs) | Graphs: DFS/BFS, topological sort, Union-Find, shortest paths, MST | 37 | 3 |
| [`06_dynamic_programming/`](06_dynamic_programming) | Dynamic programming | 30 | – |
| [`first_attempts/`](first_attempts) | My first round, autumn 2025 | 17 | – |
| | **Total** | **148** | **8** |

148 files covering 113 distinct LeetCode problems, plus a few templates and drills that are not tied to one problem.

## How the files are named

- `NNNN_title.py`: `NNNN` is the LeetCode problem number. Files without a number are templates or drills.
- `_v2`, `_advanced`, `_iterative` and similar suffixes mark a second solution to the same problem. Many files also hold several solutions side by side.
- `attempts/` holds versions I marked at the time as incorrect, too slow or badly designed. They are kept on purpose, and some carry a comment on why they fail.
- `first_attempts/` is my earliest round. Most of it is brute force, and several files read their input from stdin.

## Status

This is a learning log and not a set of reference solutions. The code is kept as it was originally written. It has not been systematically re-verified, and some files outside `attempts/` still contain mistakes.

## Recurring themes

- Rewriting recursion as an explicit stack with a small state machine: tree traversals, balanced tree, lowest common ancestor, clone graph, word search, combinations.
- Solving one problem several ways: DFS and BFS, Union-Find, Kruskal and Prim, DFS-based and Kahn-style topological sort, 2-D DP compressed to 1-D.
- Knapsack variants: 0/1, complete, two-cost, and the difference between counting combinations and counting permutations.

## Running

Python 3.10 or newer, standard library only. Every file is standalone:

```bash
python 05_graphs/0743_network_delay_time.py
```

Some files only define functions, some print the result for a sample input, and a few wait for input on stdin.

## Index

### Two pointers and sliding window

| # | Problem | File | Notes |
|---:|---|---|---|
| 3 | Longest Substring Without Repeating Characters | [`0003_longest_substring_without_repeating_characters.py`](01_two_pointers_sliding_window/0003_longest_substring_without_repeating_characters.py) | sliding window with last-seen index map |
| 11 | Container With Most Water | [`0011_container_with_most_water.py`](01_two_pointers_sliding_window/0011_container_with_most_water.py) | two pointers from both ends |
| 11 | Container With Most Water | [`0011_container_with_most_water_v2.py`](01_two_pointers_sliding_window/0011_container_with_most_water_v2.py) | later second attempt |
| 15 | 3Sum | [`0015_3sum.py`](01_two_pointers_sliding_window/0015_3sum.py) | sort + two pointers; manual and set-based de-duplication |
| 15 | 3Sum | [`0015_3sum_advanced.py`](01_two_pointers_sliding_window/0015_3sum_advanced.py) | manual de-duplication variant |
| 15 | 3Sum, generalised to N-Sum | [`0015_3sum_to_nsum.py`](01_two_pointers_sliding_window/0015_3sum_to_nsum.py) | recursive N-Sum and a backtracking version |
| 16 | 3Sum Closest | [`0016_3sum_closest.py`](01_two_pointers_sliding_window/0016_3sum_closest.py) | two pointers |
| 76 | Minimum Window Substring | [`0076_minimum_window_substring.py`](01_two_pointers_sliding_window/0076_minimum_window_substring.py) | need/window counters; first (wrong) attempt kept in the file |
| 424 | Longest Repeating Character Replacement | [`0424_longest_repeating_character_replacement.py`](01_two_pointers_sliding_window/0424_longest_repeating_character_replacement.py) | sliding window |

### Strings

| # | Problem | File | Notes |
|---:|---|---|---|
| 8 | String to Integer (atoi) | [`0008_string_to_integer_atoi.py`](02_strings/0008_string_to_integer_atoi.py) | manual parsing with 32-bit clamp |
| 12 | Integer to Roman | [`0012_integer_to_roman.py`](02_strings/0012_integer_to_roman.py) | digit by digit |
| 13 | Roman to Integer | [`0013_roman_to_integer.py`](02_strings/0013_roman_to_integer.py) |  |
| – | Pattern match where `?` makes the previous character optional | [`query_match.py`](02_strings/query_match.py) | recursive |

### Backtracking

| # | Problem | File | Notes |
|---:|---|---|---|
| 17 | Letter Combinations of a Phone Number | [`0017_letter_combinations_of_a_phone_number.py`](03_backtracking/0017_letter_combinations_of_a_phone_number.py) | recursion on the last digit |
| 22 | Generate Parentheses | [`0022_generate_parentheses.py`](03_backtracking/0022_generate_parentheses.py) | open/close counters |
| 37 | Sudoku Solver | [`0037_sudoku_solver.py`](03_backtracking/0037_sudoku_solver.py) |  |
| 39 | Combination Sum | [`0039_combination_sum.py`](03_backtracking/0039_combination_sum.py) | candidates reusable |
| 40 | Combination Sum II | [`0040_combination_sum_ii.py`](03_backtracking/0040_combination_sum_ii.py) |  |
| 46 | Permutations | [`0046_permutations.py`](03_backtracking/0046_permutations.py) |  |
| 47 | Permutations II | [`0047_permutations_ii.py`](03_backtracking/0047_permutations_ii.py) | sort + `used[]` de-duplication |
| 51 | N-Queens | [`0051_n_queens.py`](03_backtracking/0051_n_queens.py) |  |
| 51 | N-Queens | [`attempts/0051_n_queens__bad_method.py`](03_backtracking/attempts/0051_n_queens__bad_method.py) | marked: bad method |
| 77 | Combinations | [`0077_combinations.py`](03_backtracking/0077_combinations.py) |  |
| 77 | Combinations | [`0077_combinations_iterative.py`](03_backtracking/0077_combinations_iterative.py) | recursion rewritten with an explicit stack |
| 78 | Subsets | [`0078_subsets.py`](03_backtracking/0078_subsets.py) | built from k-combinations for k = 0..n |
| 78 | Subsets | [`0078_subsets_advanced.py`](03_backtracking/0078_subsets_advanced.py) | collect every node of the search tree |
| 79 | Word Search | [`0079_word_search.py`](03_backtracking/0079_word_search.py) | DFS backtracking, plus an explicit-stack state machine |
| 79 | Word Search | [`attempts/0079_word_search__incorrect.py`](03_backtracking/attempts/0079_word_search__incorrect.py) | marked: incorrect |
| 89 | Gray Code | [`0089_gray_code.py`](03_backtracking/0089_gray_code.py) | backtracking search |
| 90 | Subsets II | [`0090_subsets_ii.py`](03_backtracking/0090_subsets_ii.py) | sort + skip duplicates at the same depth |
| 90 | Subsets II | [`attempts/0090_subsets_ii__incorrect.py`](03_backtracking/attempts/0090_subsets_ii__incorrect.py) | marked: incorrect |
| 93 | Restore IP Addresses | [`0093_restore_ip_addresses.py`](03_backtracking/0093_restore_ip_addresses.py) |  |

### Binary trees and BSTs

| # | Problem | File | Notes |
|---:|---|---|---|
| 94 | Binary Tree Inorder Traversal | [`0094_binary_tree_inorder_traversal.py`](04_trees/0094_binary_tree_inorder_traversal.py) | recursive and iterative |
| 98 | Validate Binary Search Tree | [`0098_validate_binary_search_tree.py`](04_trees/0098_validate_binary_search_tree.py) | (low, high) bounds passed down |
| 98 | Validate Binary Search Tree | [`0098_validate_binary_search_tree_advanced.py`](04_trees/0098_validate_binary_search_tree_advanced.py) | inorder, compare with previous value |
| 98 | Validate Binary Search Tree | [`0098_validate_binary_search_tree_v2.py`](04_trees/0098_validate_binary_search_tree_v2.py) | inorder, compare with previous value |
| 98 | Validate Binary Search Tree | [`attempts/0098_validate_binary_search_tree__incorrect.py`](04_trees/attempts/0098_validate_binary_search_tree__incorrect.py) | marked: incorrect |
| 99 | Recover Binary Search Tree | [`0099_recover_binary_search_tree.py`](04_trees/0099_recover_binary_search_tree.py) | inorder, locate the inverted pair |
| 101 | Symmetric Tree | [`0101_symmetric_tree.py`](04_trees/0101_symmetric_tree.py) | recursive, explicit-stack and BFS versions |
| 102 | Binary Tree Level Order Traversal | [`0102_binary_tree_level_order_traversal.py`](04_trees/0102_binary_tree_level_order_traversal.py) | BFS by level |
| 105 | Construct Binary Tree from Preorder and Inorder Traversal | [`0105_construct_binary_tree_from_preorder_and_inorder_traversal.py`](04_trees/0105_construct_binary_tree_from_preorder_and_inorder_traversal.py) | recursive slicing |
| 106 | Construct Binary Tree from Inorder and Postorder Traversal | [`0106_construct_binary_tree_from_inorder_and_postorder_traversal.py`](04_trees/0106_construct_binary_tree_from_inorder_and_postorder_traversal.py) | recursive slicing; index hash-map version |
| 110 | Balanced Binary Tree | [`0110_balanced_binary_tree.py`](04_trees/0110_balanced_binary_tree.py) | bottom-up depth with -1 sentinel; explicit-stack versions |
| 111 | Minimum Depth of Binary Tree | [`0111_minimum_depth_of_binary_tree.py`](04_trees/0111_minimum_depth_of_binary_tree.py) | DFS and BFS |
| 112 | Path Sum | [`0112_path_sum.py`](04_trees/0112_path_sum.py) | DFS |
| 113 | Path Sum II | [`0113_path_sum_ii.py`](04_trees/0113_path_sum_ii.py) | DFS carrying the path |
| 113 | Path Sum II | [`attempts/0113_path_sum_ii__incorrect.py`](04_trees/attempts/0113_path_sum_ii__incorrect.py) | marked: incorrect |
| 114 | Flatten Binary Tree to Linked List | [`0114_flatten_binary_tree_to_linked_list.py`](04_trees/0114_flatten_binary_tree_to_linked_list.py) | post-order DFS |
| 124 | Binary Tree Maximum Path Sum | [`0124_binary_tree_maximum_path_sum.py`](04_trees/0124_binary_tree_maximum_path_sum.py) | post-order DFS with a running maximum |
| 144 | Binary Tree Preorder Traversal | [`0144_binary_tree_preorder_traversal.py`](04_trees/0144_binary_tree_preorder_traversal.py) | recursive and iterative |
| 145 | Binary Tree Postorder Traversal | [`0145_binary_tree_postorder_traversal.py`](04_trees/0145_binary_tree_postorder_traversal.py) | recursive, iterative with `prev`, explicit-stack state machine |
| 199 | Binary Tree Right Side View | [`0199_binary_tree_right_side_view.py`](04_trees/0199_binary_tree_right_side_view.py) | BFS and right-first DFS |
| 226 | Invert Binary Tree | [`0226_invert_binary_tree.py`](04_trees/0226_invert_binary_tree.py) | recursive and two iterative versions |
| 226 | Invert Binary Tree | [`0226_invert_binary_tree_swap_the_value.py`](04_trees/0226_invert_binary_tree_swap_the_value.py) | level-order variant that swaps values |
| 230 | Kth Smallest Element in a BST | [`0230_kth_smallest_element_in_a_bst.py`](04_trees/0230_kth_smallest_element_in_a_bst.py) | inorder counter |
| 235 | Lowest Common Ancestor of a Binary Search Tree | [`0235_lowest_common_ancestor_of_a_binary_search_tree.py`](04_trees/0235_lowest_common_ancestor_of_a_binary_search_tree.py) | uses BST ordering |
| 236 | Lowest Common Ancestor of a Binary Tree | [`0236_lowest_common_ancestor_of_a_binary_tree.py`](04_trees/0236_lowest_common_ancestor_of_a_binary_tree.py) | recursive and explicit-stack versions |
| 257 | Binary Tree Paths | [`0257_binary_tree_paths.py`](04_trees/0257_binary_tree_paths.py) | DFS |
| 337 | House Robber III | [`0337_house_robber_iii.py`](04_trees/0337_house_robber_iii.py) | two-state DFS, then a single pass returning (rob, skip) |
| 450 | Delete Node in a BST | [`0450_delete_node_in_a_bst.py`](04_trees/0450_delete_node_in_a_bst.py) | first attempt (marked wrong in the file) and a version returning the new subtree root |
| 543 | Diameter of Binary Tree | [`0543_diameter_of_binary_tree.py`](04_trees/0543_diameter_of_binary_tree.py) | two versions |
| 700 | Search in a Binary Search Tree | [`0700_search_in_a_binary_search_tree.py`](04_trees/0700_search_in_a_binary_search_tree.py) |  |
| 701 | Insert into a Binary Search Tree | [`0701_insert_into_a_binary_search_tree.py`](04_trees/0701_insert_into_a_binary_search_tree.py) | recursive insert at a leaf |
| – | Traversal drills | [`traversal_practice.py`](04_trees/traversal_practice.py) | preorder four ways, postorder iterative |

### Graphs: DFS/BFS, topological sort, Union-Find, shortest paths, MST

| # | Problem | File | Notes |
|---:|---|---|---|
| 64 | Minimum Path Sum | [`0064_minimum_path_sum.py`](05_graphs/0064_minimum_path_sum.py) | best-first search with a heap |
| 120 | Triangle | [`0120_triangle.py`](05_graphs/0120_triangle.py) | best-first search with a heap |
| 126 | Word Ladder II | [`0126_word_ladder_ii.py`](05_graphs/0126_word_ladder_ii.py) | BFS layers, then DFS backwards from the end word |
| 126 | Word Ladder II | [`attempts/0126_word_ladder_ii__incorrect.py`](05_graphs/attempts/0126_word_ladder_ii__incorrect.py) | marked: incorrect |
| 127 | Word Ladder | [`0127_word_ladder.py`](05_graphs/0127_word_ladder.py) | BFS; neighbours by letter substitution |
| 130 | Surrounded Regions | [`0130_surrounded_regions.py`](05_graphs/0130_surrounded_regions.py) | wrong first try kept; region-collecting DFS; flood from the border |
| 133 | Clone Graph | [`0133_clone_graph.py`](05_graphs/0133_clone_graph.py) | DFS with an old-to-new map; explicit-stack versions |
| 133 | Clone Graph | [`attempts/0133_clone_graph__totally_wrong.py`](05_graphs/attempts/0133_clone_graph__totally_wrong.py) | marked: totally wrong |
| 200 | Number of Islands | [`0200_number_of_islands.py`](05_graphs/0200_number_of_islands.py) | DFS |
| 207 | Course Schedule | [`0207_course_schedule.py`](05_graphs/0207_course_schedule.py) | DFS with path set; three-colour DFS; topological order by DFS and by Kahn's BFS |
| 269 | Alien Dictionary | [`0269_alien_dictionary.py`](05_graphs/0269_alien_dictionary.py) | topological sort |
| 286 | Walls and Gates | [`0286_walls_and_gates.py`](05_graphs/0286_walls_and_gates.py) | multi-source BFS |
| 323 | Number of Connected Components in an Undirected Graph | [`0323_number_of_connected_components_in_an_undirected_graph.py`](05_graphs/0323_number_of_connected_components_in_an_undirected_graph.py) | BFS and Union-Find |
| 329 | Longest Increasing Path in a Matrix | [`0329_longest_increasing_path_in_a_matrix.py`](05_graphs/0329_longest_increasing_path_in_a_matrix.py) | DFS with memo |
| 332 | Reconstruct Itinerary | [`0332_reconstruct_itinerary.py`](05_graphs/0332_reconstruct_itinerary.py) | post-order DFS over sorted edges |
| 417 | Pacific Atlantic Water Flow | [`0417_pacific_atlantic_water_flow.py`](05_graphs/0417_pacific_atlantic_water_flow.py) | reverse flood by DFS; BFS version |
| 684 | Redundant Connection | [`0684_redundant_connection.py`](05_graphs/0684_redundant_connection.py) | Union-Find |
| 721 | Accounts Merge | [`0721_accounts_merge.py`](05_graphs/0721_accounts_merge.py) | Union-Find |
| 733 | Flood Fill | [`0733_flood_fill.py`](05_graphs/0733_flood_fill.py) | DFS |
| 743 | Network Delay Time | [`0743_network_delay_time.py`](05_graphs/0743_network_delay_time.py) | Dijkstra |
| 785 | Is Graph Bipartite? | [`0785_is_graph_bipartite.py`](05_graphs/0785_is_graph_bipartite.py) | BFS two-colouring |
| 787 | Cheapest Flights Within K Stops | [`0787_cheapest_flights_within_k_stops.py`](05_graphs/0787_cheapest_flights_within_k_stops.py) | heap-based search; level-by-level BFS |
| 797 | All Paths From Source to Target | [`0797_all_paths_from_source_to_target.py`](05_graphs/0797_all_paths_from_source_to_target.py) | DFS on a DAG |
| 841 | Keys and Rooms | [`0841_keys_and_rooms.py`](05_graphs/0841_keys_and_rooms.py) | DFS; explicit-stack version |
| 886 | Possible Bipartition | [`0886_possible_bipartition.py`](05_graphs/0886_possible_bipartition.py) | BFS two-colouring |
| 931 | Minimum Falling Path Sum | [`0931_minimum_falling_path_sum.py`](05_graphs/0931_minimum_falling_path_sum.py) | best-first search with a heap |
| 994 | Rotting Oranges | [`0994_rotting_oranges.py`](05_graphs/0994_rotting_oranges.py) | multi-source BFS |
| 1135 | Connecting Cities With Minimum Cost | [`1135_connecting_cities_with_minimum_cost.py`](05_graphs/1135_connecting_cities_with_minimum_cost.py) | Kruskal (Union-Find) and Prim (heap) |
| 1192 | Critical Connections in a Network | [`1192_critical_connections_in_a_network.py`](05_graphs/1192_critical_connections_in_a_network.py) | Tarjan bridges (disc/low) |
| 1514 | Path with Maximum Probability | [`1514_path_with_maximum_probability.py`](05_graphs/1514_path_with_maximum_probability.py) | Dijkstra on probabilities |
| 1584 | Min Cost to Connect All Points | [`1584_min_cost_to_connect_all_points.py`](05_graphs/1584_min_cost_to_connect_all_points.py) | Prim, O(n^2) |
| – | All paths in a directed graph with cycles | [`all_paths_in_cyclic_directed_graph.py`](05_graphs/all_paths_in_cyclic_directed_graph.py) | DFS with visited backtracking |
| – | Cycle detection in a directed graph | [`detect_cycle_in_directed_graph.py`](05_graphs/detect_cycle_in_directed_graph.py) | three-colour DFS on an adjacency list |
| – | Does a route exist between two nodes | [`dfs_find_route.py`](05_graphs/dfs_find_route.py) | plain DFS |
| – | Dijkstra template | [`dijkstra.py`](05_graphs/dijkstra.py) | heap |
| – | Tarjan strongly connected components | [`tarjan_scc.py`](05_graphs/tarjan_scc.py) |  |
| – | Cycle detection in a directed graph | [`attempts/detect_cycle_in_directed_graph__timeout.py`](05_graphs/attempts/detect_cycle_in_directed_graph__timeout.py) | marked: timeout |

### Dynamic programming

| # | Problem | File | Notes |
|---:|---|---|---|
| 5 | Longest Palindromic Substring | [`0005_longest_palindromic_substring.py`](06_dynamic_programming/0005_longest_palindromic_substring.py) | interval DP |
| 44 | Wildcard Matching | [`0044_wildcard_matching.py`](06_dynamic_programming/0044_wildcard_matching.py) | 2-D DP |
| 62 | Unique Paths | [`0062_unique_paths.py`](06_dynamic_programming/0062_unique_paths.py) | grid DP |
| 63 | Unique Paths II | [`0063_unique_paths_ii.py`](06_dynamic_programming/0063_unique_paths_ii.py) | grid DP |
| 64 | Minimum Path Sum | [`0064_minimum_path_sum.py`](06_dynamic_programming/0064_minimum_path_sum.py) | grid DP |
| 70 | Climbing Stairs | [`0070_climbing_stairs.py`](06_dynamic_programming/0070_climbing_stairs.py) | 1-D DP |
| 72 | Edit Distance | [`0072_edit_distance.py`](06_dynamic_programming/0072_edit_distance.py) | 2-D DP over insert / delete / replace |
| 115 | Distinct Subsequences | [`0115_distinct_subsequences.py`](06_dynamic_programming/0115_distinct_subsequences.py) | 2-D DP |
| 121 | Best Time to Buy and Sell Stock | [`0121_best_time_to_buy_and_sell_stock.py`](06_dynamic_programming/0121_best_time_to_buy_and_sell_stock.py) | running minimum |
| 122 | Best Time to Buy and Sell Stock II | [`0122_best_time_to_buy_and_sell_stock_ii.py`](06_dynamic_programming/0122_best_time_to_buy_and_sell_stock_ii.py) | cash/hold state DP, then compressed |
| 124 | Binary Tree Maximum Path Sum | [`0124_binary_tree_maximum_path_sum.py`](06_dynamic_programming/0124_binary_tree_maximum_path_sum.py) | tree DP |
| 188 | Best Time to Buy and Sell Stock IV | [`0188_best_time_to_buy_and_sell_stock_iv.py`](06_dynamic_programming/0188_best_time_to_buy_and_sell_stock_iv.py) | state DP per transaction count; wrong attempt kept in the file |
| 198 | House Robber | [`0198_house_robber.py`](06_dynamic_programming/0198_house_robber.py) | 1-D DP, filled backwards |
| 213 | House Robber II | [`0213_house_robber_ii.py`](06_dynamic_programming/0213_house_robber_ii.py) | two linear passes |
| 221 | Maximal Square | [`0221_maximal_square.py`](06_dynamic_programming/0221_maximal_square.py) | largest square ending at (i, j) |
| 279 | Perfect Squares | [`0279_perfect_squares.py`](06_dynamic_programming/0279_perfect_squares.py) | same shape as Coin Change |
| 300 | Longest Increasing Subsequence | [`0300_longest_increasing_subsequence.py`](06_dynamic_programming/0300_longest_increasing_subsequence.py) |  |
| 309 | Best Time to Buy and Sell Stock with Cooldown | [`0309_best_time_to_buy_and_sell_stock_with_cooldown.py`](06_dynamic_programming/0309_best_time_to_buy_and_sell_stock_with_cooldown.py) | state DP |
| 322 | Coin Change | [`0322_coin_change.py`](06_dynamic_programming/0322_coin_change.py) | greedy counter-example, then DP |
| 337 | House Robber III | [`0337_house_robber_iii.py`](06_dynamic_programming/0337_house_robber_iii.py) | tree DP returning (take, skip) |
| 377 | Combination Sum IV | [`0377_combination_sum_iv.py`](06_dynamic_programming/0377_combination_sum_iv.py) | permutation-type knapsack; wrong attempt kept in the file |
| 416 | Partition Equal Subset Sum | [`0416_partition_equal_subset_sum.py`](06_dynamic_programming/0416_partition_equal_subset_sum.py) | 0/1 knapsack, 1-D |
| 474 | Ones and Zeroes | [`0474_ones_and_zeroes.py`](06_dynamic_programming/0474_ones_and_zeroes.py) | 0/1 knapsack with two costs |
| 494 | Target Sum | [`0494_target_sum.py`](06_dynamic_programming/0494_target_sum.py) | 0/1 knapsack with an offset |
| 518 | Coin Change II | [`0518_coin_change_ii.py`](06_dynamic_programming/0518_coin_change_ii.py) | complete knapsack, 2-D and 1-D |
| 543 | Diameter of Binary Tree | [`0543_diameter_of_binary_tree.py`](06_dynamic_programming/0543_diameter_of_binary_tree.py) | tree DP |
| 718 | Maximum Length of Repeated Subarray | [`0718_maximum_length_of_repeated_subarray.py`](06_dynamic_programming/0718_maximum_length_of_repeated_subarray.py) | longest common suffix table |
| 746 | Min Cost Climbing Stairs | [`0746_min_cost_climbing_stairs.py`](06_dynamic_programming/0746_min_cost_climbing_stairs.py) | 1-D DP |
| 968 | Binary Tree Cameras | [`0968_binary_tree_cameras.py`](06_dynamic_programming/0968_binary_tree_cameras.py) | three-state post-order; first attempt kept in the file |
| 1143 | Longest Common Subsequence | [`1143_longest_common_subsequence.py`](06_dynamic_programming/1143_longest_common_subsequence.py) | 2-D DP |

### My first round, autumn 2025

| # | Problem | File | Notes |
|---:|---|---|---|
| 2 | Add Two Numbers | [`0002_add_two_numbers.py`](first_attempts/0002_add_two_numbers.py) | on Python lists |
| 3 | Longest Substring Without Repeating Characters | [`0003_longest_substring_without_repeating_characters.py`](first_attempts/0003_longest_substring_without_repeating_characters.py) | brute force |
| 5 | Longest Palindromic Substring | [`0005_longest_palindromic_substring.py`](first_attempts/0005_longest_palindromic_substring.py) | brute force |
| 6 | Zigzag Conversion | [`0006_zigzag_conversion.py`](first_attempts/0006_zigzag_conversion.py) |  |
| 8 | String to Integer (atoi) | [`0008_string_to_integer_atoi.py`](first_attempts/0008_string_to_integer_atoi.py) |  |
| 14 | Longest Common Prefix | [`0014_longest_common_prefix.py`](first_attempts/0014_longest_common_prefix.py) |  |
| 17 | Letter Combinations of a Phone Number | [`0017_letter_combinations_of_a_phone_number.py`](first_attempts/0017_letter_combinations_of_a_phone_number.py) | iterative product |
| 20 | Valid Parentheses | [`0020_valid_parentheses.py`](first_attempts/0020_valid_parentheses.py) | stack |
| 22 | Generate Parentheses | [`0022_generate_parentheses.py`](first_attempts/0022_generate_parentheses.py) | wrong first idea kept, then recursion |
| 30 | Substring with Concatenation of All Words | [`0030_substring_with_concatenation_of_all_words.py`](first_attempts/0030_substring_with_concatenation_of_all_words.py) |  |
| 32 | Longest Valid Parentheses | [`0032_longest_valid_parentheses.py`](first_attempts/0032_longest_valid_parentheses.py) | brute force |
| 38 | Count and Say | [`0038_count_and_say.py`](first_attempts/0038_count_and_say.py) | run-length encoding, recursive |
| 43 | Multiply Strings | [`0043_multiply_strings.py`](first_attempts/0043_multiply_strings.py) | schoolbook multiplication |
| 43 | Multiply Strings | [`0043_multiply_strings_v2.py`](first_attempts/0043_multiply_strings_v2.py) | schoolbook multiplication |
| 49 | Group Anagrams | [`0049_group_anagrams.py`](first_attempts/0049_group_anagrams.py) | sorted-string key |
| – | Quicksort | [`quicksort.py`](first_attempts/quicksort.py) | list comprehensions |
| – | Run-length decoding | [`run_length_decode.py`](first_attempts/run_length_decode.py) | regex |

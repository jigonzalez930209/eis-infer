//! The nesting levels of the repair's continuation order.

use super::nesting_repair::nesting_levels;

#[test]
fn levels_follow_the_longest_chain_of_submodels() {
    // 0 ⊂ 1 ⊂ 3, 0 ⊂ 2 ⊂ 3, 4 alone; 3 also contains 0 directly.
    let inner_of = vec![vec![], vec![0], vec![0], vec![1, 2, 0], vec![]];
    assert_eq!(nesting_levels(&inner_of), vec![0, 1, 1, 2, 0]);
}

#[test]
fn levels_are_order_independent() {
    // The chain listed outer-first: 0 ⊃ 1 ⊃ 2.
    let inner_of = vec![vec![1], vec![2], vec![]];
    assert_eq!(nesting_levels(&inner_of), vec![2, 1, 0]);
}

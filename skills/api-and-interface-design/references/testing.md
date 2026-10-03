# Meaningful verification
Test observable contracts and failures, not the implementation's wording. For a bug, establish that the test fails for the bug before the fix, then passes afterward. Cover boundary values, missing/invalid inputs, error propagation, and duplicate/retry behavior when relevant. Keep database tests in an isolated test database; never point them at production.

Mock checks show that code sends or handles the modeled request. They do not prove current provider APIs, entitlements, or writes. A browser check exercises the rendered interaction, but only the devices and states actually run. Document skipped evidence rather than calling it a pass. Avoid blanket test ratios, coverage targets, or a full new test harness for low-impact edits.

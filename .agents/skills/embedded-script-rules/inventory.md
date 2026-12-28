### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 99 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 1 -> True | Equivalent: with `fences` false, `fence` is never assigned (its one assignment is guarded by `fences`), so the operand cannot change the branch. |
| 99 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 102 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 102 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 102 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 104 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 104 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 104 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 104 | or operand 1 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 104 | or operand 2 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 107 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 111 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 115 | continue -> pass | Caught by `test_a_wrapped_line_is_not_also_read_as_written` |
| 118 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 135 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 138 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 140 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 153 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 153 | or operand 1 -> False | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 153 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 154 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 155 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 156 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 160 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 163 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 166 | while condition -> False | Equivalent: leading blank lines are ignored by every reader (markers start the note, the hyphen search skips blanks, kept text stops at the first empty line). |
| 166 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 166 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 168 | while condition -> False | Equivalent: trailing blank lines are ignored by every reader, for the same reason. |
| 168 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 168 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 170 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 182 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 184 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 187 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 190 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 192 | ifexp condition -> True | Caught by `test_a_wrap_can_make_a_change_release` |
| 194 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 194 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 199 | ifexp condition -> True | Caught by `test_release_as_rejects_values_with_a_valid_looking_fragment` |
| 200 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 211 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 213 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 214 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 214 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 215 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 216 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 218 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 218 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 221 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 222 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 223 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 224 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 224 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 224 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 225 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 226 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 227 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 228 | return -> pass | Equivalent: it is the last statement; falling through also returns None. |
| 240 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 242 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 242 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 243 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 244 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 257 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 258 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 261 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 263 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 263 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 263 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 263 | and operand 3 -> True | Equivalent: when `header[2]` is false, `subject` is empty, so adding it to the text changes no `<details>` match. |
| 263 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 267 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 283 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 284 | ifexp condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 285 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 285 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 285 | and operand 2 -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 294 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 294 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 294 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 295 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 303 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 304 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 306 | return -> pass | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 318 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 319 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 320 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 325 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 333 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 338 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 338 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 338 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 338 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 338 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 338 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check and the suite asserts the first. |
| 340 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 346 | continue -> pass | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 355 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 356 | ifexp condition -> True | Caught by `test_a_valid_footer_exposed_by_a_repaired_continuation_releases` |
| 358 | ifexp condition -> True | Caught by `test_release_as_is_checked_when_release_please_repairs_a_body_line` |
| 361 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 363 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 363 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 363 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 363 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 369 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 369 | and operand 1 -> True | Equivalent: when no repair ran, the candidates and changelog reason are unchanged. |
| 369 | and operand 2 -> True | Caught by `test_release_as_is_checked_when_release_please_repairs_a_body_line` |
| 369 | and operand 3 -> True | Caught by `test_release_as_recovery_leaves_unrelated_malformed_entries_alone` |
| 372 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 376 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 376 | and operand 1 -> True (the `any(...) and problem is None` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 376 | and operand 1 -> True (the `why and html` chain) | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 376 | and operand 2 -> True (the `why and html` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 376 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 384 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 384 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 384 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 388 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 401 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 431 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 433 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 435 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 437 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 441 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 450 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 450 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 450 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 454 | ifexp condition -> True | Not a rule: a message's wording (which tail the Release-As problem ends with); both tails are errors the suite already asserts. |
| 462 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 462 | and operand 1 -> True | Equivalent: reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 462 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 469 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 469 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 469 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 482 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 512 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 514 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 514 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 514 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 520 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 523 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 533 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 534 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 542 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 545 | ifexp condition -> True | Not a rule: a message's wording (`it drops` versus `they drop`). |
| 546 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 552 | if condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 555 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 555 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 560 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 564 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 568 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 568 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 568 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 568 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 574 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 574 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 574 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 581 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 581 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 581 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

### `templates/test-python.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 7 | return -> pass | Caught by `test_dependency_markers_select_what_real_pip_selects` |
| 10 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 10 | and operand 1 -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 10 | and operand 2 -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 13 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 20 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 38 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 38 | and operand 1 -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 38 | and operand 2 -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 45 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 48 | return -> pass | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 53 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 59 | ifexp condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 67 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 69 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 69 | and operand 1 -> True | Caught by `test_dependency_markers_select_what_real_pip_selects` |
| 69 | and operand 2 -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 71 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 73 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 73 | and operand 1 -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 73 | and operand 2 -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 76 | return -> pass | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 77 | ifexp condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 90 | while condition -> False | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 94 | ifexp condition -> True | Caught by `test_dependency_markers_select_what_real_pip_selects` |
| 95 | if condition -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 95 | and operand 1 -> True | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 95 | and operand 2 -> True | Caught by `test_dependency_markers_select_what_real_pip_selects` |
| 96 | continue -> pass | Caught by `test_dependency_markers_select_what_real_pip_selects` |
| 97 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 99 | continue -> pass | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 100 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 103 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 107 | if condition -> True | Caught by a test time limit (the suite never ends) |
| 110 | return -> pass | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 111 | ifexp condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` (added) |
| 112 | while condition -> False | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 114 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 115 | break -> pass | Caught by a test time limit (the suite never ends) |
| 117 | ifexp condition -> True | Equivalent: the install step reads the output with `deps=$(...)`, which strips the lone empty line, and `[ -n "$deps" ]` guards the rest. |

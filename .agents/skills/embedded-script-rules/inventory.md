### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 98 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 98 | and operand 1 -> True | Equivalent: with `fences` false, `fence` is never assigned (its one assignment is guarded by `fences`), so the operand cannot change the branch. |
| 98 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 101 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 101 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 103 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 103 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 103 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 103 | or operand 1 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 103 | or operand 2 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 106 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 110 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 114 | continue -> pass | Caught by `test_a_wrapped_line_is_not_also_read_as_written` |
| 117 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 134 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 137 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 139 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 152 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 152 | or operand 1 -> False | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 152 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 153 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 154 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 155 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 159 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 162 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 165 | while condition -> False | Equivalent: leading blank lines are ignored by every reader (markers start the note, the hyphen search skips blanks, kept text stops at the first empty line). |
| 165 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 165 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 167 | while condition -> False | Equivalent: trailing blank lines are ignored by every reader, for the same reason. |
| 167 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 167 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 169 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 181 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 183 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 186 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 189 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 191 | ifexp condition -> True | Caught by `test_a_wrap_can_make_a_change_release` |
| 193 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 193 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 198 | ifexp condition -> True | Caught by `test_release_as_rejects_values_with_a_valid_looking_fragment` |
| 199 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 210 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 212 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 213 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 213 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 213 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 213 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 213 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 214 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 215 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 216 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 217 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 217 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 220 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 221 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 222 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 223 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 223 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 223 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 224 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 225 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 226 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 227 | return -> pass | Equivalent: it is the last statement; falling through also returns None. |
| 239 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 241 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 241 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 241 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 241 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 241 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 242 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 243 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 256 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 257 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 260 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 262 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 262 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 262 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 262 | and operand 3 -> True | Equivalent: when `header[2]` is false, `subject` is empty, so adding it to the text changes no `<details>` match. |
| 262 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 266 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 282 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 283 | ifexp condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 284 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 284 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 284 | and operand 2 -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 293 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 293 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 293 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 294 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 302 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 303 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 305 | return -> pass | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 317 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 318 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 319 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 324 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 332 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 337 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 337 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 337 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 337 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 337 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 337 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check and the suite asserts the first. |
| 339 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 345 | continue -> pass | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 354 | if condition -> True | Equivalent: when no body line needs repair, reparsing reads identical text. |
| 355 | ifexp condition -> True | Caught by `test_a_valid_footer_exposed_by_a_repaired_continuation_releases` |
| 358 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 360 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 360 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 360 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 360 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 366 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 366 | and operand 1 -> True | Equivalent: when no repair ran, the candidates and changelog reason are unchanged. |
| 366 | and operand 2 -> True | Caught by `test_release_as_is_checked_when_release_please_repairs_a_body_line` |
| 366 | and operand 3 -> True | Caught by `test_release_as_recovery_leaves_unrelated_malformed_entries_alone` |
| 369 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 373 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 373 | and operand 1 -> True (the `any(...) and problem is None` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 373 | and operand 1 -> True (the `why and html` chain) | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 373 | and operand 2 -> True (the `why and html` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 373 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 381 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 381 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 381 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 385 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 398 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 428 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 430 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 432 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 434 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 438 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 447 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 447 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 447 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 451 | ifexp condition -> True | Not a rule: a message's wording (which tail the Release-As problem ends with); both tails are errors the suite already asserts. |
| 459 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 459 | and operand 1 -> True | Equivalent: reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 459 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 466 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 466 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 466 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 479 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 479 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 479 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 509 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 511 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 511 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 511 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 517 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 520 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 530 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 531 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 539 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 542 | ifexp condition -> True | Not a rule: a message's wording (`it drops` versus `they drop`). |
| 543 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 549 | if condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 552 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 552 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 557 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 561 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 565 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 565 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 565 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 565 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 571 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 571 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 571 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 578 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 578 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 578 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

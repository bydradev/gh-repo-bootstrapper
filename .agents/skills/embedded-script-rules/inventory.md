### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 82 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 82 | and operand 1 -> True | Equivalent: with `fences` false, `fence` is never assigned (its one assignment is guarded by `fences`), so the operand cannot change the branch. |
| 82 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 83 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 83 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 83 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 83 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 83 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 85 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 85 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 85 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 87 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 87 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 87 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 87 | or operand 1 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 87 | or operand 2 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 90 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 94 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 98 | continue -> pass | Caught by `test_a_wrapped_line_is_not_also_read_as_written` |
| 101 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 118 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 121 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 123 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 136 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 136 | or operand 1 -> False | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 136 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 137 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 138 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 139 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 143 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 146 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 149 | while condition -> False | Equivalent: leading blank lines are ignored by every reader (markers start the note, the hyphen search skips blanks, kept text stops at the first empty line). |
| 149 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 149 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 151 | while condition -> False | Equivalent: trailing blank lines are ignored by every reader, for the same reason. |
| 151 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 151 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 153 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 165 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 167 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 170 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 173 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 175 | ifexp condition -> True | Caught by `test_a_wrap_can_make_a_change_release` |
| 177 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 177 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 188 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 190 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 191 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 191 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 192 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 193 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 194 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 195 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 195 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 198 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 199 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 200 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 201 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 201 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 201 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 202 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 204 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 204 | and operand 1 -> True | Caught by `test_a_footer_that_only_looks_like_a_version_is_no_release` |
| 204 | and operand 2 -> True | Caught by `test_a_release_as_footer_releases` |
| 204 | or operand 1 -> False | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 204 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 205 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 206 | return -> pass | Equivalent: it is the last statement; falling through also returns None. |
| 218 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 220 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 220 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 220 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 220 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 220 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 221 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 222 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 235 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 236 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 239 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 241 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 241 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 241 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 241 | and operand 3 -> True | Equivalent: when `header[2]` is false, `subject` is empty, so adding it to the text changes no `<details>` match. |
| 241 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 245 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 261 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 262 | ifexp condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 263 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 263 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 263 | and operand 2 -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 269 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 269 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 269 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 270 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 278 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 279 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 281 | return -> pass | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 293 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 294 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 295 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 300 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 308 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 313 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 313 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 313 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 313 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check and the suite asserts the first. |
| 313 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 313 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 315 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 321 | continue -> pass | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 325 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 332 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 334 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 334 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 334 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 334 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 340 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 340 | and operand 1 -> True (the `any(...) and problem is None` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 340 | and operand 2 -> True (the `any(...) and problem is None` chain) | Not a rule: which of two errors is reported; both fail the check. |
| 340 | and operand 1 -> True (the `why and html` chain) | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 340 | and operand 2 -> True (the `why and html` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 348 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 348 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 348 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 352 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 365 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 395 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 397 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 399 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 401 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 405 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 406 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 415 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 415 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 415 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 419 | ifexp condition -> True | Not a rule: a message's wording (which tail the Release-As problem ends with); both tails are errors the suite already asserts. |
| 427 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 427 | and operand 1 -> True | Caught by `test_a_release_as_footer_releases` |
| 427 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 434 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 434 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 434 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 447 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 447 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 447 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 477 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 479 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 479 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 479 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 485 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 488 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 498 | ifexp condition -> True | Not a rule: a message's wording (the wrapped entry is named as its type or as breaking). |
| 499 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 507 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 510 | ifexp condition -> True | Not a rule: a message's wording (`it drops` versus `they drop`). |
| 511 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 517 | if condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 520 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 520 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 525 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 529 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 533 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 533 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 533 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 533 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 539 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 539 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 539 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 546 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 546 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 546 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

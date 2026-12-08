### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 82 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 82 | and operand 1 -> True | Equivalent: with `fences` false, `fence` is never assigned (its one assignment is guarded by `fences`), so the operand cannot change the branch. |
| 82 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 83 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 83 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 83 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 83 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 83 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 85 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 85 | and operand 1 -> True | Equivalent: `fence` is set while `fences` is false, and every later read of `fence` is guarded by `fences`. |
| 85 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 87 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 87 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 87 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` (added) |
| 87 | or operand 1 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 87 | or operand 2 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 90 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 94 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 98 | continue -> pass | Caught by `test_a_wrapped_line_is_not_also_read_as_written` (added) |
| 101 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 118 | if condition -> True | Unreachable: the source always starts with the title line, and `SPLIT` only splits before a type, so no part is empty. |
| 121 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 123 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 136 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 136 | or operand 1 -> False | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 136 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 137 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 138 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 139 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 143 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 146 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 149 | while condition -> False | Equivalent: leading blank lines are ignored by every reader (markers start the note, the hyphen search skips blanks, kept text stops at the first empty line). |
| 149 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 149 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 151 | while condition -> False | Equivalent: trailing blank lines are ignored by every reader, for the same reason. |
| 151 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 151 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 153 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 165 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 167 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 170 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 173 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 175 | ifexp condition -> True | Caught by `test_a_wrap_can_make_a_change_release` |
| 177 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 177 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 188 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 190 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 191 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 191 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 191 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` (added) |
| 192 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 193 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 194 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 195 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 195 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 195 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 198 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 199 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 200 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 201 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 201 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 201 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 202 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 204 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 204 | and operand 1 -> True | Caught by `test_a_footer_that_only_looks_like_a_version_is_no_release` (added) |
| 204 | and operand 2 -> True | Caught by `test_a_release_as_footer_releases` |
| 204 | or operand 1 -> False | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 204 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 205 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 206 | return -> pass | Equivalent: it is the last statement; falling through also returns None. |
| 218 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 220 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 220 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 220 | and operand 2 -> True | Equivalent: a subjectless `!` commit is parsed the same before and after the co-author block, so `breaking` and `kept_breaking` agree and no message reads the flag. |
| 220 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 220 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 221 | return -> pass | Equivalent: when the guard holds, the subject is non-empty, so `note` is already true and the final return gives the same answer. |
| 222 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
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
| 263 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 263 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 263 | and operand 2 -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 269 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 269 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 269 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` (added) |
| 270 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 278 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 279 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 281 | return -> pass | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 293 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 294 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 295 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 300 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 308 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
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
| 334 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 334 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 334 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 334 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 340 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 340 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 340 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 340 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 340 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 348 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 348 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 348 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 352 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 365 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 395 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 397 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 399 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 401 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 405 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 406 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 415 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 415 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 415 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 419 | ifexp condition -> True | Not a rule: a message's wording (which tail the Release-As problem ends with); both tails are errors the suite already asserts. |
| 427 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 427 | and operand 1 -> True | Caught by `test_a_release_as_footer_releases` |
| 427 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 434 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 434 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 434 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` (added) |
| 447 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 447 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 447 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 477 | ifexp condition -> True | Not a rule: a message's wording (the dropped entry is named as its type or as breaking). |
| 479 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 479 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 479 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 485 | ifexp condition -> True | Not a rule: a message's wording (whether the title hint is offered). |
| 488 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 498 | ifexp condition -> True | Not a rule: a message's wording (the wrapped entry is named as its type or as breaking). |
| 499 | ifexp condition -> True | Not a rule: a message's wording (`listed` singular versus plural). |
| 507 | ifexp condition -> True | Not a rule: a message's wording (entry singular versus plural). |
| 510 | ifexp condition -> True | Not a rule: a message's wording (`it drops` versus `they drop`). |
| 511 | ifexp condition -> True | Not a rule: a message's wording (the feat-bump sentence). |
| 517 | if condition -> True | Not a rule: a message's wording (which of two errors explains the dropped entries). |
| 520 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 520 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 525 | ifexp condition -> True | Not a rule: a message's wording (entry singular versus plural). |
| 529 | ifexp condition -> True | Not a rule: a message's wording (the rewrap sentence). |
| 533 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
| 533 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 533 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` (added) |
| 533 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 539 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` (added) |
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
| 111 | ifexp condition -> True | Equivalent: with no dev extra, `extras.get("dev", [])` is empty, so the while loop reaches the same fixed point from `{"dev"}` or `set()`. |
| 112 | while condition -> False | Caught by `test_a_project_that_is_not_a_package_installs_with_real_pip` |
| 114 | if condition -> True | Caught by `test_installs_the_dependency_set_the_project_declares` |
| 115 | break -> pass | Caught by a test time limit (the suite never ends) |
| 117 | ifexp condition -> True | Equivalent: the install step reads the output with `deps=$(...)`, which strips the lone empty line, and `[ -n "$deps" ]` guards the rest. |

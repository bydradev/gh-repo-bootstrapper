### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 93 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 93 | and operand 1 -> True | Equivalent: with `fences` false, `fence` is never assigned (its one assignment is guarded by `fences`), so the operand cannot change the branch. |
| 93 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 94 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 94 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 94 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 94 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 94 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 96 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 96 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 96 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 98 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 98 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 98 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 98 | or operand 1 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 98 | or operand 2 -> False | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 101 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 105 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 109 | continue -> pass | Caught by `test_a_wrapped_line_is_not_also_read_as_written` |
| 112 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 129 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 132 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 134 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 147 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 147 | or operand 1 -> False | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 147 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 148 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 149 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 150 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 154 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 157 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 160 | while condition -> False | Equivalent: leading blank lines are ignored by every reader (markers start the note, the hyphen search skips blanks, kept text stops at the first empty line). |
| 160 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 160 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 162 | while condition -> False | Equivalent: trailing blank lines are ignored by every reader, for the same reason. |
| 162 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 162 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 164 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 176 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 178 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 181 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 184 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 186 | ifexp condition -> True | Caught by `test_a_wrap_can_make_a_change_release` |
| 188 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 188 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 193 | ifexp condition -> True | Caught by `test_release_as_rejects_values_with_a_valid_looking_fragment` |
| 194 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 205 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 207 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 208 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 208 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 208 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 208 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 208 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 209 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 210 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 211 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 212 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 212 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 212 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 212 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 212 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 215 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 216 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 217 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 218 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 218 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 219 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 220 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 221 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 222 | return -> pass | Equivalent: it is the last statement; falling through also returns None. |
| 234 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 236 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 236 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 236 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 236 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 236 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 237 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 238 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 251 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 252 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 255 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 257 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 257 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 257 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 257 | and operand 3 -> True | Equivalent: when `header[2]` is false, `subject` is empty, so adding it to the text changes no `<details>` match. |
| 257 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 261 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 277 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 278 | ifexp condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 279 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 279 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 279 | and operand 2 -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 288 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 288 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 288 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 289 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 297 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 298 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 300 | return -> pass | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 312 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 313 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 314 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 319 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 327 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 332 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 332 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 332 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 332 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 332 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 332 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check and the suite asserts the first. |
| 334 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 340 | continue -> pass | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 344 | if condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 351 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 353 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 353 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 353 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 353 | and operand 3 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 359 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 359 | and operand 1 -> True (the `any(...) and problem is None` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 359 | and operand 1 -> True (the `why and html` chain) | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 359 | and operand 2 -> True (the `why and html` chain) | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 359 | and operand 2 -> True (the `any(...) and problem is None` chain) | Not a rule: which of two errors is reported; both fail the check. |
| 367 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 367 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 367 | and operand 2 -> True | Not a rule: which of two errors is reported; both fail the check. |
| 371 | ifexp condition -> True | Caught by `test_a_line_github_wraps_into_one_release_please_cannot_parse_fails` |
| 384 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 414 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 416 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 418 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 420 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 424 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 433 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 433 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 433 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 437 | ifexp condition -> True | Not a rule: a message's wording (which tail the Release-As problem ends with); both tails are errors the suite already asserts. |
| 445 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 445 | and operand 1 -> True | Equivalent: reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 445 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 452 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 452 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 452 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 465 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 465 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 465 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 495 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 497 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 497 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 497 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 503 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 506 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 516 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 517 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 525 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 528 | ifexp condition -> True | Not a rule: a message's wording (`it drops` versus `they drop`). |
| 529 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 535 | if condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 538 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 538 | ifexp condition -> True | Not a rule: a message's wording (article, entry singular versus plural). |
| 543 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 547 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 551 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 551 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 551 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 551 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 557 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 557 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 557 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 564 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 564 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 564 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

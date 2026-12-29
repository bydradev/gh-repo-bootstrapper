### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 99 | and operand 1 -> True | Equivalent: With `fences` false, `fence` is never assigned, so the operand cannot change the branch. |
| 99 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 99 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 102 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 102 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 102 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 104 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 104 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 104 | or operand 1 -> False | Caught by `test_a_wrap_outside_a_fence_can_expose_a_footer_in_an_indented_line` |
| 104 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 104 | or operand 2 -> False | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 107 | if condition -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 111 | ifexp condition -> True | Caught by `test_release_as_preserves_non_javascript_whitespace_when_github_wraps` |
| 115 | continue -> pass | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 118 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 135 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 138 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 140 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 153 | or operand 1 -> False | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 153 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 153 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 154 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 155 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 156 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 160 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 163 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 166 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 166 | while condition -> False | Equivalent: Leading blank lines are ignored by every reader. Markers start the note, the hyphen search skips blanks, and kept text stops at the first empty line. |
| 166 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 168 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 168 | while condition -> False | Equivalent: Trailing blank lines are ignored by every reader for the same reason. |
| 168 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 170 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 182 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 184 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 187 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 190 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 192 | ifexp condition -> True | Caught by `test_a_footer_reparse_drops_an_entry_with_a_malformed_continuation` |
| 194 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 194 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 199 | ifexp condition -> True | Caught by `test_release_as_rejects_values_with_a_valid_looking_fragment` |
| 200 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 211 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 213 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 214 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 214 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 214 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 215 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 216 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 218 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 218 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 221 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 222 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 223 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 224 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 224 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 224 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 225 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 226 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 227 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 228 | return -> pass | Equivalent: Falling through the function also returns `None`. |
| 240 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 242 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 242 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 242 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 243 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 244 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 257 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 258 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 261 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 263 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 263 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 263 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 263 | and operand 3 -> True | Equivalent: When the title has no bang, the subject included in the text is already empty, so it cannot change the HTML match. |
| 263 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 267 | return -> pass | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 284 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 285 | ifexp condition -> True | Caught by `test_a_malformed_prose_footer_drops_no_release_entry` |
| 286 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 291 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 303 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 303 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 303 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 304 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 315 | if condition -> True | Caught by `test_scope_recovery_can_replace_a_migration_note_after_wrapping` (companion file) |
| 316 | return -> pass | Caught by `test_a_footer_reparse_drops_an_entry_with_a_malformed_continuation` |
| 321 | if condition -> True | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 322 | return -> pass | Caught by `test_scope_recovery_can_replace_a_migration_note_after_wrapping` (companion file) |
| 323 | if condition -> True | Caught by `test_scope_recovery_does_not_silently_replace_a_migration_note` (companion file) |
| 325 | if condition -> True | Caught by `test_scope_recovery_does_not_silently_replace_a_migration_note` (companion file) |
| 326 | break -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 327 | return -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 332 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 333 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 335 | return -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 348 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 349 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 350 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 355 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 364 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 369 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 369 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 369 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 369 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 369 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 369 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 372 | or operand 1 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 372 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 372 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 378 | continue -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 384 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 386 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 388 | and operand 1 -> True | Not a rule: the unresolved scope error already fails before a note diagnosis. |
| 388 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 388 | and operand 2 -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 388 | or operand 1 -> False | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 388 | or operand 2 -> False | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 388 | or operand 3 -> False | Equivalent: only the reading without trailers supplies the note warning. |
| 392 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 393 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 393 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 393 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 400 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 402 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 402 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 402 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 402 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 411 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 411 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 411 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 411 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 411 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 419 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 419 | or operand 1 -> False | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 419 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 419 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 419 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 427 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 438 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 452 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 452 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 452 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 456 | ifexp condition -> True | Not a rule: changes the suggested rewrite when the trailers lose a release. Both messages fail the check. |
| 464 | and operand 1 -> True | Equivalent: Reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 464 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 464 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 470 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 470 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 470 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 483 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 483 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 483 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 489 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 515 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 517 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 517 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 517 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 521 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 526 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 529 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 539 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 540 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 548 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 551 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 552 | and operand 1 -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 552 | ifexp condition -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 552 | and operand 2 -> True | Caught by `test_a_retained_release_as_controls_the_version_when_a_feat_drops` (companion file) |
| 558 | if condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 561 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 561 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 566 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 570 | ifexp condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (companion file) |
| 593 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 595 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 597 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 599 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 604 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 604 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 604 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 604 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 610 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 610 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 610 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 617 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 617 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 617 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

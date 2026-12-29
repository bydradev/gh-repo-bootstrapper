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
| 166 | while condition -> False | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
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
| 316 | ifexp condition -> True | Caught by `test_scope_recovery_does_not_drop_inline_migration_guidance` (companion file) |
| 326 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 326 | if condition -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 326 | and operand 2 -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 327 | return -> pass | Caught by `test_scope_recovery_does_not_drop_inline_migration_guidance` (companion file) |
| 328 | if condition -> True | Caught by `test_scope_recovery_can_replace_a_migration_note_after_wrapping` (companion file) |
| 329 | return -> pass | Caught by `test_a_footer_reparse_drops_an_entry_with_a_malformed_continuation` |
| 336 | if condition -> True | Caught by `test_scope_recovery_detects_note_promotion_under_a_following_footer` (companion file) |
| 337 | return -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 341 | if condition -> True | Caught by `test_scope_recovery_detects_note_promotion_under_a_following_footer` (companion file) |
| 343 | if condition -> True | Caught by `test_scope_recovery_detects_lost_guidance_across_a_blank_continuation` (companion file) |
| 344 | break -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 350 | and operand 1 -> True | Caught by `test_scope_recovery_does_not_silently_replace_a_migration_note` (companion file) |
| 350 | if condition -> True | Caught by `test_scope_recovery_does_not_silently_replace_a_migration_note` (companion file) |
| 350 | and operand 2 -> True | Caught by `test_scope_recovery_detects_guidance_lost_before_an_authored_final_line` (companion file) |
| 353 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 353 | if condition -> True | Equivalent: Without a final automatic continuation, the last authored text is empty or already selected. |
| 353 | and operand 2 -> True | Equivalent: When the final continuation was authored, its text is already the selected note. |
| 356 | return -> pass | Caught by `test_scope_recovery_detects_note_promotion_under_a_following_footer` (companion file) |
| 361 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 362 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 364 | return -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 377 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 378 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 379 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 384 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 393 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 398 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 398 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 398 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 398 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 398 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 398 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 401 | or operand 1 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 401 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 401 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 407 | continue -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 413 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 415 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 417 | and operand 1 -> True | Not a rule: the unresolved scope error already fails before a note diagnosis. |
| 417 | if condition -> True | Not a rule: the scope error takes precedence, and the trailer-bearing reading does not supply the note warning. |
| 417 | and operand 2 -> True | Equivalent: only the reading without trailers supplies the note warning. |
| 421 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 422 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 422 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 422 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 429 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 431 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 431 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 431 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 431 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 440 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 440 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 440 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 440 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 440 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 448 | if condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 448 | or operand 1 -> False | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 448 | and operand 1 -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 448 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 448 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 456 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 467 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 482 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 482 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 486 | ifexp condition -> True | Not a rule: changes the suggested rewrite when the trailers lose a release. Both messages fail the check. |
| 494 | and operand 1 -> True | Equivalent: Reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 494 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 494 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 500 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 500 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 500 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 513 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 513 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 513 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 519 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 545 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 547 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 547 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 547 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 551 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 556 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 559 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 569 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 570 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 578 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 581 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 582 | and operand 1 -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 582 | ifexp condition -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 582 | and operand 2 -> True | Caught by `test_a_retained_release_as_controls_the_version_when_a_feat_drops` (companion file) |
| 588 | if condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 591 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 591 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 596 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 600 | ifexp condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (companion file) |
| 623 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 625 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 627 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 629 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 634 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 634 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 634 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 634 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 640 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 640 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 640 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 647 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 647 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 647 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

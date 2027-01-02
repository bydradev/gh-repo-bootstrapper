### `templates/pr-title-check.yml`

| Line | Rule switched off | Test that catches it, or why none |
| --- | --- | --- |
| 100 | and operand 1 -> True | Equivalent: With `fences` false, `fence` is never assigned, so the operand cannot change the branch. |
| 100 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 100 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | and operand 1 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | if condition -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | and operand 3 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 101 | and operand 4 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 103 | and operand 1 -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 103 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 103 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 105 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 105 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 105 | or operand 1 -> False | Caught by `test_a_wrap_outside_a_fence_can_expose_a_footer_in_an_indented_line` |
| 105 | and operand 2 -> True | Caught by `test_a_fence_closes_only_on_its_own_marker` |
| 105 | or operand 2 -> False | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 108 | if condition -> True | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 112 | ifexp condition -> True | Caught by `test_release_as_preserves_non_javascript_whitespace_when_github_wraps` |
| 116 | continue -> pass | Caught by `test_a_long_fence_line_is_wrapped_when_fences_are_not_honoured` (added) |
| 119 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 136 | if condition -> True | Caught by `test_an_empty_title_is_named_as_missing` (added) |
| 139 | ifexp condition -> True | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 141 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 154 | or operand 1 -> False | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 154 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 154 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 155 | continue -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 156 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 157 | break -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 161 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 164 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 167 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 167 | while condition -> False | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 167 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 169 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 169 | while condition -> False | Equivalent: Trailing blank lines are ignored by every reader for the same reason. |
| 169 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 171 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 183 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 185 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 188 | ifexp condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 191 | if condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 193 | ifexp condition -> True | Caught by `test_a_footer_reparse_drops_an_entry_with_a_malformed_continuation` |
| 195 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 195 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 200 | ifexp condition -> True | Caught by `test_release_as_rejects_values_with_a_valid_looking_fragment` |
| 201 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 212 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 214 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 215 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 215 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 215 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 215 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 215 | or operand 2 -> False | Caught by `test_a_title_bang_with_a_body_breaking_marker_is_breaking` |
| 216 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 217 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 218 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 219 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 219 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 219 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 219 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 219 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 222 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 223 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 224 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 225 | or operand 1 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 225 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 225 | or operand 2 -> False | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 226 | return -> pass | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 227 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 228 | return -> pass | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 229 | return -> pass | Equivalent: Falling through the function also returns `None`. |
| 241 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 243 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 243 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 243 | and operand 2 -> True | Caught by `test_a_subjectless_bang_footer_is_breaking_only_after_the_block` (added) |
| 243 | and operand 3 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 243 | and operand 4 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 244 | return -> pass | Caught by `test_a_breaking_subject_that_ends_the_body_is_breaking_only_after_the_block` (added) |
| 245 | return -> pass | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 258 | ifexp condition -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 259 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 262 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 264 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 264 | if condition -> True | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 264 | and operand 2 -> True | Caught by `test_a_details_tag_in_a_subject_with_an_empty_note_fails` (added) |
| 264 | and operand 3 -> True | Equivalent: When the title has no bang, the subject included in the text is already empty, so it cannot change the HTML match. |
| 264 | and operand 4 -> True | Caught by `test_a_release_as_footer_names_a_details_tag_in_a_subject` (added) |
| 268 | return -> pass | Caught by `test_a_details_tag_between_markers_is_kept_text` (added) |
| 285 | if condition -> True | Caught by `test_extra_entries_count_where_release_please_reads_them` |
| 286 | ifexp condition -> True | Caught by `test_a_malformed_prose_footer_drops_no_release_entry` |
| 287 | if condition -> True | Caught by `test_a_malformed_prose_footer_drops_no_release_entry` |
| 292 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 304 | or operand 1 -> False | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 304 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 304 | or operand 2 -> False | Caught by `test_a_lost_entry_that_is_named_omits_the_title_hint` |
| 305 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 316 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 317 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 320 | return -> pass | Caught by `test_scope_recovery_keeps_all_occurrences_of_a_compound_suffix` (companion file) |
| 324 | return -> pass | Caught by `test_scope_recovery_matches_duplicate_inline_guidance_against_a_hash_footer` (companion file) |
| 334 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 335 | and operand 1 -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 335 | and operand 2 -> True | Caught by `test_scope_recovery_keeps_numbers_in_the_selected_prose` (companion file) |
| 335 | and operand 3 -> True | Caught by `test_scope_recovery_keeps_numbers_in_the_selected_prose` (companion file) |
| 335 | if condition -> True | Caught by `test_scope_recovery_keeps_numbers_in_the_selected_prose` (companion file) |
| 346 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 346 | and operand 2 -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 346 | if condition -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 347 | return -> pass | Caught by `test_scope_recovery_does_not_drop_inline_migration_guidance` (companion file) |
| 348 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 349 | return -> pass | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 356 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 357 | return -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 360 | and operand 1 -> True | Caught by `test_scope_recovery_can_select_whitespace_under_a_hash_without_an_original_note` (companion file) |
| 360 | and operand 2 -> True | Caught by `test_scope_recovery_distinguishes_breaking_status_from_blank_note_text` (companion file) |
| 360 | and operand 3 -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 360 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 361 | return -> pass | Caught by `test_scope_recovery_distinguishes_breaking_status_from_blank_note_text` (companion file) |
| 372 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 374 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_after_a_squash_rewrap` |
| 376 | if condition -> True | Caught by `test_scope_recovery_detects_lost_guidance_across_a_blank_continuation` (companion file) |
| 377 | break -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 378 | if condition -> True | Caught by `test_scope_recovery_checks_only_the_body_notes_first_paragraph_on_promotion` (companion file) |
| 381 | ifexp condition -> True | Caught by `test_scope_recovery_keeps_guidance_that_survives_in_the_fallback` (companion file) |
| 383 | if condition -> True | Caught by `test_scope_recovery_can_select_whitespace_under_a_hash_without_an_original_note` (companion file) |
| 383 | or operand 1 -> False | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 383 | or operand 2 -> False | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 383 | or operand 3 -> False | Caught by `test_scope_recovery_preserves_an_earlier_migration_note` (companion file) |
| 385 | if condition -> True | Caught by `test_scope_recovery_preserves_order_across_markers_in_one_paragraph` (companion file) |
| 388 | ifexp condition -> True | Caught by `test_scope_recovery_does_not_treat_a_colon_note_number_as_a_reference` (companion file) |
| 389 | if condition -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 392 | if condition -> True | Caught by `test_repeated_continuation_cannot_hide_lost_migration_guidance` (companion file) |
| 394 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 395 | return -> pass | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 396 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_selected_or_intentionally_indented_guidance` (companion file) |
| 396 | and operand 2 -> True | Caught by `test_scope_recovery_can_select_whitespace_under_a_hash_without_an_original_note` (companion file) |
| 396 | if condition -> True | Caught by `test_scope_recovery_can_select_whitespace_under_a_hash_without_an_original_note` (companion file) |
| 400 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 405 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 406 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 408 | return -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 421 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 422 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 423 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 428 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 437 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 442 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 442 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 442 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 442 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 442 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 442 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 445 | or operand 1 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 445 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 445 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 451 | continue -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 455 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 457 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 459 | and operand 1 -> True | Not a rule: the unresolved scope error already fails before a note diagnosis. |
| 459 | if condition -> True | Not a rule: the scope error takes precedence, and the trailer-bearing reading does not supply the note warning. |
| 459 | and operand 2 -> True | Equivalent: only the reading without trailers supplies the note warning. |
| 463 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 464 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 464 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 464 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 471 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 473 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 473 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 473 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 473 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 482 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 482 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 482 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 490 | if condition -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 497 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 497 | or operand 1 -> False | Caught by `test_partial_repair_identifies_the_footer_lost_to_a_remaining_error` |
| 497 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 499 | if condition -> True | Caught by `test_failed_retry_does_not_hide_a_release_signal_from_the_original_body` |
| 500 | continue -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 508 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 519 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 534 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 534 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 534 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 538 | ifexp condition -> True | Not a rule: changes the suggested rewrite when the trailers lose a release. Both messages fail the check. |
| 546 | and operand 1 -> True | Equivalent: Reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 546 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 546 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 552 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 552 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 552 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 565 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 565 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 565 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 571 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 597 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 599 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 599 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 599 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 603 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 608 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 611 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 621 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 622 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 630 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 633 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 634 | and operand 1 -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 634 | ifexp condition -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 634 | and operand 2 -> True | Caught by `test_a_retained_release_as_controls_the_version_when_a_feat_drops` (companion file) |
| 640 | if condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 643 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 643 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 648 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 652 | ifexp condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 675 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 677 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 679 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 681 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 686 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 686 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 686 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 686 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 692 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 692 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 692 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 699 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 699 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 699 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

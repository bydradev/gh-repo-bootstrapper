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
| 314 | and operand 1 -> True | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 314 | and operand 2 -> True | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 314 | and operand 3 -> True | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 314 | if condition -> True | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 315 | return -> pass | Caught by `test_scope_recovery_matches_complete_steps_in_the_inline_fallback` (companion file) |
| 316 | return -> pass | Equivalent: Falling through returns `None`, which is also falsy in every caller. |
| 320 | return -> pass | Caught by `test_scope_recovery_accepts_a_whole_fallback_without_reusing_an_opening` (companion file) |
| 330 | and operand 1 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 330 | and operand 2 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 330 | and operand 3 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 330 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 331 | continue -> pass | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 332 | and operand 1 -> True | Caught by `test_scope_recovery_does_not_omit_a_compound_step_to_match_a_prefix` (companion file) |
| 332 | and operand 2 -> True | Caught by `test_scope_recovery_accepts_a_whole_fallback_without_reusing_an_opening` (companion file) |
| 332 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 333 | continue -> pass | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 334 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 340 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 340 | or operand 1 -> False | Caught by `test_scope_recovery_keeps_hash_references_with_an_inline_fallback` (companion file) |
| 340 | or operand 2 -> False | Caught by `test_scope_recovery_accepts_a_whole_fallback_without_reusing_an_opening` (companion file) |
| 341 | return -> pass | Caught by `test_scope_recovery_accepts_a_whole_fallback_without_reusing_an_opening` (companion file) |
| 344 | and operand 1 -> True | Caught by `test_scope_recovery_preserves_opening_sentence_in_authored_continuation` (companion file) |
| 344 | and operand 2 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 344 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 344 | or operand 1 -> False | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 344 | or operand 2 -> False | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 345 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 349 | if condition -> True | Caught by `test_scope_recovery_detects_note_promotion_under_a_following_footer` (companion file) |
| 350 | return -> pass | Caught by `test_trailers_can_expose_a_details_tag_after_a_squash_rewrap` |
| 353 | return -> pass | Caught by `test_scope_recovery_detects_note_promotion_under_a_following_footer` (companion file) |
| 363 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 373 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 373 | and operand 2 -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 373 | if condition -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 374 | return -> pass | Caught by `test_scope_recovery_does_not_drop_inline_migration_guidance` (companion file) |
| 375 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 376 | return -> pass | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 383 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 384 | return -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 386 | and operand 1 -> True | Caught by `test_scope_recovery_does_not_invent_a_breaking_signal_for_a_reference` (companion file) |
| 386 | and operand 2 -> True | Caught by `test_scope_recovery_keeps_selected_or_intentionally_indented_guidance` (companion file) |
| 386 | and operand 3 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 386 | and operand 4 -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 386 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 387 | return -> pass | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 391 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 393 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_after_a_squash_rewrap` |
| 395 | if condition -> True | Caught by `test_scope_recovery_detects_lost_guidance_across_a_blank_continuation` (companion file) |
| 396 | break -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 397 | if condition -> True | Caught by `test_scope_recovery_checks_only_the_body_notes_first_paragraph_on_promotion` (companion file) |
| 402 | if condition -> True | Caught by `test_scope_recovery_detects_guidance_lost_before_an_authored_final_line` (companion file) |
| 405 | ifexp condition -> True | Caught by `test_scope_recovery_does_not_invent_a_breaking_signal_for_a_reference` (companion file) |
| 406 | ifexp condition -> True | Caught by `test_scope_recovery_keeps_hash_references_with_an_inline_fallback` (companion file) |
| 408 | if condition -> True | Caught by `test_repeated_continuation_cannot_hide_lost_migration_guidance` (companion file) |
| 410 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 414 | return -> pass | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 415 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_selected_or_intentionally_indented_guidance` (companion file) |
| 415 | and operand 2 -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 415 | if condition -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 419 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 424 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 425 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 427 | return -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 440 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 441 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 442 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 447 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 456 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 461 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 461 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 461 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 461 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 461 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 461 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 464 | or operand 1 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 464 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 464 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 470 | continue -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 474 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 476 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 478 | and operand 1 -> True | Not a rule: the unresolved scope error already fails before a note diagnosis. |
| 478 | if condition -> True | Not a rule: the scope error takes precedence, and the trailer-bearing reading does not supply the note warning. |
| 478 | and operand 2 -> True | Equivalent: only the reading without trailers supplies the note warning. |
| 482 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 483 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 483 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 483 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 490 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 492 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 492 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 492 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 492 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 501 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 501 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 501 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 501 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 501 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 509 | if condition -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 516 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 516 | or operand 1 -> False | Caught by `test_partial_repair_identifies_the_footer_lost_to_a_remaining_error` |
| 516 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 518 | if condition -> True | Caught by `test_failed_retry_does_not_hide_a_release_signal_from_the_original_body` |
| 519 | continue -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 527 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 538 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 553 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 553 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 553 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 557 | ifexp condition -> True | Not a rule: changes the suggested rewrite when the trailers lose a release. Both messages fail the check. |
| 565 | and operand 1 -> True | Equivalent: Reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 565 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 565 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 571 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 571 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 571 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 584 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 584 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 584 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 590 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 616 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 618 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 618 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 618 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 622 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 627 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 630 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 640 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 641 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 649 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 652 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 653 | and operand 1 -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 653 | ifexp condition -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 653 | and operand 2 -> True | Caught by `test_a_retained_release_as_controls_the_version_when_a_feat_drops` (companion file) |
| 659 | if condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 662 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 662 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 667 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 671 | ifexp condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 694 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 696 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 698 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 700 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 705 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 705 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 705 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 705 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 711 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 711 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 711 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 718 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 718 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 718 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

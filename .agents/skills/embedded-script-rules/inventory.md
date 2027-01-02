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
| 315 | return -> pass | Caught by `test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps` (companion file) |
| 316 | return -> pass | Equivalent: Falling through returns `None`, which is also falsy in every caller. |
| 323 | ifexp condition -> True | Caught by `test_scope_recovery_preserves_opening_sentence_in_authored_continuation` (companion file) |
| 328 | while condition -> False | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 333 | and operand 1 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 333 | and operand 2 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 333 | and operand 3 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 333 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 333 | or operand 1 -> False | Caught by `test_repeated_continuation_cannot_hide_lost_migration_guidance` (companion file) |
| 333 | or operand 2 -> False | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 334 | continue -> pass | Caught by `test_repeated_continuation_cannot_hide_lost_migration_guidance` (companion file) |
| 339 | and operand 1 -> True | Caught by `test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps` (companion file) |
| 339 | and operand 2 -> True | Caught by `test_scope_recovery_preserves_an_exact_fallback_before_a_separate_step` (companion file) |
| 339 | and operand 3 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 339 | while condition -> False | Caught by `test_scope_recovery_preserves_consolidated_authored_guidance` (companion file) |
| 342 | and operand 1 -> True | Caught by `test_scope_recovery_rejects_an_incomplete_step_match` (companion file) |
| 342 | and operand 2 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 342 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 342 | or operand 1 -> False | Caught by `test_scope_recovery_checks_each_repair_in_a_populated_note` (companion file) |
| 342 | or operand 2 -> False | Caught by `test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps` (companion file) |
| 345 | if condition -> True | Caught by `test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps` (companion file) |
| 347 | break -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 352 | if condition -> True | Caught by `test_scope_recovery_does_not_reuse_one_exact_note_for_two_steps` (companion file) |
| 353 | return -> pass | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 356 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 366 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 376 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_safe_inline_migration_guidance` (companion file) |
| 376 | and operand 2 -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 376 | if condition -> True | Caught by `test_a_repaired_body_line_preserves_the_title_and_extra_entries` |
| 377 | return -> pass | Caught by `test_scope_recovery_does_not_drop_inline_migration_guidance` (companion file) |
| 378 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 379 | return -> pass | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 386 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 387 | return -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 389 | and operand 1 -> True | Caught by `test_scope_recovery_does_not_invent_a_breaking_signal_for_a_reference` (companion file) |
| 389 | and operand 2 -> True | Caught by `test_scope_recovery_keeps_selected_or_intentionally_indented_guidance` (companion file) |
| 389 | and operand 3 -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 389 | and operand 4 -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 389 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 390 | return -> pass | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 394 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 396 | if condition -> True | Caught by `test_trailers_can_expose_a_details_tag_after_a_squash_rewrap` |
| 398 | if condition -> True | Caught by `test_scope_recovery_detects_lost_guidance_across_a_blank_continuation` (companion file) |
| 399 | break -> pass | Caught by `test_scope_recovery_keeps_safe_breaking_notes` (companion file) |
| 400 | if condition -> True | Caught by `test_scope_recovery_checks_only_the_body_notes_first_paragraph_on_promotion` (companion file) |
| 405 | if condition -> True | Caught by `test_scope_recovery_detects_guidance_lost_before_an_authored_final_line` (companion file) |
| 408 | ifexp condition -> True | Caught by `test_scope_recovery_does_not_invent_a_breaking_signal_for_a_reference` (companion file) |
| 410 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 414 | if condition -> True | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 418 | return -> pass | Caught by `test_trailers_can_expose_a_details_tag_in_a_breaking_change_note` |
| 419 | and operand 1 -> True | Caught by `test_scope_recovery_keeps_selected_or_intentionally_indented_guidance` (companion file) |
| 419 | and operand 2 -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 419 | if condition -> True | Caught by `test_scope_recovery_empty_note_can_select_whitespace_after_authored_text` (companion file) |
| 423 | return -> pass | Caught by `test_direct_scope_recovery_keeps_guidance_before_a_detached_paragraph` (companion file) |
| 428 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 429 | return -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 431 | return -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 444 | ifexp condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 445 | ifexp condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 446 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 451 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 460 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 465 | and operand 1 -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 465 | if condition -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 465 | or operand 1 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 465 | and operand 2 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 465 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 465 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 468 | or operand 1 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 468 | if condition -> True | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 468 | or operand 2 -> False | Caught by `test_an_entry_scope_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 474 | continue -> pass | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 478 | if condition -> True | Caught by `test_repair_indents_breaking_marker_lines_only_after_a_parser_error` |
| 480 | ifexp condition -> True | Caught by `test_a_dropped_footer_can_be_the_only_release_entry` |
| 482 | and operand 1 -> True | Not a rule: the unresolved scope error already fails before a note diagnosis. |
| 482 | if condition -> True | Not a rule: the scope error takes precedence, and the trailer-bearing reading does not supply the note warning. |
| 482 | and operand 2 -> True | Equivalent: only the reading without trailers supplies the note warning. |
| 486 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 487 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 487 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 487 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 494 | if condition -> True | Caught by `test_a_release_as_footer_releases` |
| 496 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 496 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 496 | and operand 2 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 496 | and operand 3 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 505 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 505 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 505 | and operand 1 -> True | Caught by `test_a_details_tag_the_changelog_keeps_as_html_fails` |
| 505 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 505 | and operand 2 -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 513 | if condition -> True | Not a rule: controls which of two errors is reported. Both fail the check. |
| 520 | if condition -> True | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 520 | or operand 1 -> False | Caught by `test_partial_repair_identifies_the_footer_lost_to_a_remaining_error` |
| 520 | or operand 2 -> False | Caught by `test_a_dropped_footer_still_counts_when_its_whole_message_cannot_parse` |
| 522 | if condition -> True | Caught by `test_failed_retry_does_not_hide_a_release_signal_from_the_original_body` |
| 523 | continue -> pass | Caught by `test_a_line_release_please_cannot_parse_fails_when_it_drops_a_change` |
| 531 | return -> pass | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 542 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 557 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 557 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 557 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 561 | ifexp condition -> True | Not a rule: changes the suggested rewrite when the trailers lose a release. Both messages fail the check. |
| 569 | and operand 1 -> True | Equivalent: Reaching this point with a selected version implies that a valid footer supplied a release reason. |
| 569 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 569 | and operand 2 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 575 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 575 | if condition -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 575 | and operand 2 -> True | Caught by `test_a_bare_marker_under_a_bang_title_is_breaking_only_after_the_block` |
| 588 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 588 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 588 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 594 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 620 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 622 | and operand 1 -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 622 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 622 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 626 | ifexp condition -> True | Caught by `test_a_retained_release_as_keeps_the_version_when_breaking_status_changes` (companion file) |
| 631 | ifexp condition -> True | Caught by `test_the_dropped_entry_message_fits_the_entry` (companion file) |
| 634 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 644 | ifexp condition -> True | Caught by `test_a_wrapped_entry_of_an_unreleased_type_is_named_breaking` (added) |
| 645 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 653 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 656 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 657 | and operand 1 -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 657 | ifexp condition -> True | Caught by `test_a_retained_mixed_case_feat_keeps_the_version_bump` (companion file) |
| 657 | and operand 2 -> True | Caught by `test_a_retained_release_as_controls_the_version_when_a_feat_drops` (companion file) |
| 663 | if condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 666 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 666 | ifexp condition -> True | Not a rule: changes singular or plural wording in an error message. |
| 671 | ifexp condition -> True | Caught by `test_an_entry_only_a_trailing_footer_gives_fails_either_answer` (companion file) |
| 675 | ifexp condition -> True | Caught by `test_a_lost_entry_of_a_released_type_is_listed` (added) |
| 698 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 700 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 702 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 704 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 709 | and operand 1 -> True | Caught by `test_a_title_release_please_cannot_parse_releases_nothing` |
| 709 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 709 | and operand 2 -> True | Caught by `test_an_unparsable_title_passes_when_the_body_releases` |
| 709 | and operand 3 -> True | Caught by `test_an_answer_that_disagrees_with_the_title_type_fails` |
| 715 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 715 | if condition -> True | Caught by `test_a_bang_with_no_subject_is_not_a_breaking_change` |
| 715 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 722 | and operand 1 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 722 | if condition -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |
| 722 | and operand 2 -> True | Caught by `test_a_breaking_change_releases_whatever_its_type` |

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

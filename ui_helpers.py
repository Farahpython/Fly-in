def update_typing_animation(
    current_time,
    titles,
    current_line,
    char_index,
    animation_state,
    cursor_visible,
    last_update,
    last_cursor_update,
    typing_speed,
    cursor_speed
):
    if animation_state == "typing":
        if current_time - last_update >= typing_speed:
            char_index += 1
            last_update = current_time
            if char_index >= len(titles[current_line]):
                if current_line < len(titles) - 1:
                    current_line += 1
                    char_index = 0
                else:
                    animation_state = "finished"
                    last_cursor_update = current_time
    elif animation_state == "finished":
        if current_time - last_cursor_update >= cursor_speed:
            cursor_visible = not cursor_visible
            last_cursor_update = current_time
    return (
        current_line,
        char_index,
        animation_state,
        cursor_visible,
        last_update,
        last_cursor_update
    )

vscode 快捷键绑定
======================

.. image:: /_static/keyboard_shortcuts.png

.. code-block:: json

    [
        {
            "key": "alt+l",
            "command": "cursorRight",
            "when": "textInputFocus"
        },
        {
            "key": "right",
            "command": "-cursorRight",
            "when": "textInputFocus"
        },
        {
            "key": "ctrl+l",
            "command": "cursorRightSelect",
            "when": "textInputFocus"
        },
        {
            "key": "shift+right",
            "command": "-cursorRightSelect",
            "when": "textInputFocus"
        },
        {
            "key": "alt+oem_1",
            "command": "cursorEnd",
            "when": "textInputFocus"
        },
        {
            "key": "end",
            "command": "-cursorEnd",
            "when": "textInputFocus"
        },
        {
            "key": "alt+f",
            "command": "cursorLineStart"
        },
        {
            "key": "alt+k",
            "command": "cursorUp",
            "when": "textInputFocus"
        },
        {
            "key": "up",
            "command": "-cursorUp",
            "when": "textInputFocus"
        },
        {
            "key": "alt+j",
            "command": "cursorDown",
            "when": "textInputFocus"
        },
        {
            "key": "down",
            "command": "-cursorDown",
            "when": "textInputFocus"
        },
        {
            "key": "alt+h",
            "command": "cursorLeft",
            "when": "textInputFocus"
        },
        {
            "key": "left",
            "command": "-cursorLeft",
            "when": "textInputFocus"
        }
    ]
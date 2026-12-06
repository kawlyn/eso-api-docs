+++
title = "SelectChatterOption"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# SelectChatterOption

Selects a specific chatter option by its index.

## Signature

```lua
SelectChatterOption(luaindex optionIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| optionIndex | luaindex | The index of the chatter option to select. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SelectChatterOption(dialog.data.chatterOptionIndex)

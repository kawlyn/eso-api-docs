+++
title = "SelectTitle"
api_version = "101051"
category = "General"
+++

# SelectTitle

Selects a title for the player based on the provided index, or clears the title if nil is provided.

## Signature

```lua
SelectTitle(*luaindex:nilable* _titleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| titleIndex | luaindex:nilable | The index of the title to select, or nil to clear the title. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Select a specific title by index
SelectTitle(5)

-- Clear the title
SelectTitle(nil)

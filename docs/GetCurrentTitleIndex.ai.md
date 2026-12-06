+++
title = "GetCurrentTitleIndex"
api_version = "101051"
category = "General"
+++

# GetCurrentTitleIndex

Returns the index of the player's currently equipped title.

## Signature

```lua
GetCurrentTitleIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| titleIndex | luaindex:nilable | The index of the player's currently equipped title, or `nil` if no title is equipped. |

## Example

```lua
local currentTitleIndex = GetCurrentTitleIndex()
if currentTitleIndex == nil then
    return 1
end

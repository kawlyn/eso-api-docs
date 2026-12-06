+++
title = "GetNumChatCategories"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetNumChatCategories

Returns the total number of chat categories available in the game.

## Signature

```lua
GetNumChatCategories()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCategories | integer | The total number of chat categories. |

## Example

```lua
for i = 1, GetNumChatCategories() do
    -- Logic for each category
end

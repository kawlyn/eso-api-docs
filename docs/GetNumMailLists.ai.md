+++
title = "GetNumMailLists"
api_version = "101051"
category = "General"
+++

# GetNumMailLists

Returns the total number of mail lists available to the player.

## Signature

```lua
GetNumMailLists()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMailLists | integer | Returns the total number of mail lists available to the player. |

## Example

```lua
local numMailLists = GetNumMailLists()
for i = 1, numMailLists do
    -- Process mail list
end

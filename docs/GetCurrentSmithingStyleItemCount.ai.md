+++
title = "GetCurrentSmithingStyleItemCount"
api_version = "101051"
category = "General"
+++

# GetCurrentSmithingStyleItemCount

Returns the number of items of the specified smithing style currently in the player's inventory.

## Signature

```lua
GetCurrentSmithingStyleItemCount(*integer* _itemStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the smithing style to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of items of the specified style currently in the player's inventory. |

## Example

```lua
local stackCount = GetCurrentSmithingStyleItemCount(GetUniversalStyleId())

+++
title = "IsSmithingStyleKnown"
api_version = "101051"
category = "General"
+++

# IsSmithingStyleKnown

Determines whether the player knows a specific smithing style pattern.

## Signature

```lua
IsSmithingStyleKnown(integer itemStyleId, luaindex patternIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the smithing style. |
| patternIndex | luaindex | The index of the pattern within the style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool | `true` if the player knows the style pattern, `false` otherwise. |

## Example

```lua
local itemStyleId = 12345
local patternIndex = 1

if IsSmithingStyleKnown(itemStyleId, patternIndex) then
    print("You know this style pattern.")
else
    print("You do not know this style pattern.")
end

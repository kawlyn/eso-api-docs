+++
title = "GetMaxLevel"
api_version = "101051"
category = "General"
+++

# GetMaxLevel

Returns the maximum character level allowed in the game.

## Signature

```lua
GetMaxLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxLevel | integer | The maximum character level allowed in the game. |

## Example

```lua
local maxPlayerLevel = GetMaxLevel()
if level > maxPlayerLevel then
    level = maxPlayerLevel
end

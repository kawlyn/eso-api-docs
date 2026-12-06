+++
title = "GetCurrentRaidScore"
api_version = "101051"
category = "General"
+++

# GetCurrentRaidScore

Returns the current score for the active raid.

## Signature

```lua
GetCurrentRaidScore()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| score | integer | The current score for the active raid. |

## Example

```lua
local currentScore = GetCurrentRaidScore()
print("Current raid score: " .. currentScore)

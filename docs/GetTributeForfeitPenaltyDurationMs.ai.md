+++
title = "GetTributeForfeitPenaltyDurationMs"
api_version = "101051"
category = "General"
+++

# GetTributeForfeitPenaltyDurationMs

Returns the duration of the penalty in milliseconds if a player concedes in Tribute mode.

## Signature

```lua
GetTributeForfeitPenaltyDurationMs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| forfeitPenaltyMs | integer | The duration of the penalty in milliseconds. |

## Example

```lua
local forfeitPenaltyMs = GetTributeForfeitPenaltyDurationMs()

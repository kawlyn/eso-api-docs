+++
title = "GetSecondsPlayed"
api_version = "101051"
category = "General"
+++

# GetSecondsPlayed

Returns the total number of seconds the player has played the character.

## Signature

```lua
GetSecondsPlayed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsPlayed | integer | The total number of seconds the player has played the character. |

## Example

```lua
local playedTime = ZO_FormatTime(GetSecondsPlayed(), TIME_FORMAT_STYLE_DESCRIPTIVE, TIME_FORMAT_PRECISION_SECONDS)

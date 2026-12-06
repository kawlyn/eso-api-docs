+++
title = "GetKioskBidWindowSecondsRemaining"
api_version = "101051"
category = "General"
+++

# GetKioskBidWindowSecondsRemaining

Returns the number of seconds remaining in the current kiosk bidding window.

## Signature

```lua
GetKioskBidWindowSecondsRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| secondsRemaining | integer | The number of seconds remaining in the current kiosk bidding window. |

## Example

```lua
local secsRemaining = GetKioskBidWindowSecondsRemaining()
local ownershipDuration = ZO_FormatTimeLargestTwo(secsRemaining, TIME_FORMAT_STYLE_DESCRIPTIVE)
print(ownershipDuration)

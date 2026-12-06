+++
title = "IsTimedActivityExcludedFromHUDClaimPrompt"
api_version = "101051"
category = "General"
+++

# IsTimedActivityExcludedFromHUDClaimPrompt

Checks whether a timed activity is excluded from the HUD claim prompt based on the provided activity ID.

## Signature

```lua
IsTimedActivityExcludedFromHUDClaimPrompt(*integer* _timedActivityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timedActivityId | integer | The ID of the timed activity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isExcluded | bool | True if the activity is excluded, false otherwise. |

## Example

```lua
local isExcluded = IsTimedActivityExcludedFromHUDClaimPrompt(12345)

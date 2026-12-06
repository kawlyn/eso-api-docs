+++
title = "GetPendingTributeClubExperience"
api_version = "101051"
category = "General"
+++

# GetPendingTributeClubExperience

Returns the amount of pending experience points for the Tribute Club.

## Signature

```lua
GetPendingTributeClubExperience()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingClubXP | integer | The amount of pending experience points for the Tribute Club. |

## Example

```lua
self.playerClubXP = GetPendingTributeClubExperience()

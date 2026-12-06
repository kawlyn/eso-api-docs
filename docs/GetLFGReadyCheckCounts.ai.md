+++
title = "GetLFGReadyCheckCounts"
api_version = "101051"
category = "General"
+++

# GetLFGReadyCheckCounts

Returns the number of players who have accepted or are pending acceptance for a LFG Ready Check, separated by role.

## Signature

```lua
GetLFGReadyCheckCounts()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tanksAccepted | integer | The number of tanks who have accepted the ready check. |
| tanksPending | integer | The number of tanks who have not yet responded to the ready check. |
| healersAccepted | integer | The number of healers who have accepted the ready check. |
| healersPending | integer | The number of healers who have not yet responded to the ready check. |
| dpsAccepted | integer | The number of DPS who have accepted the ready check. |
| dpsPending | integer | The number of DPS who have not yet responded to the ready check. |

## Example

```lua
local tanksAccepted, tanksPending, healersAccepted, healersPending, dpsAccepted, dpsPending = GetLFGReadyCheckCounts()
local pendingTotal = tanksPending + healersPending + dpsPending
local total = pendingTotal + tanksAccepted + healersAccepted + dpsAccepted

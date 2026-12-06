+++
title = "GetCurrentBattlegroundShutdownTimer"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundShutdownTimer

Returns the time remaining in milliseconds until the battleground shuts down, or nil if not applicable.

## Signature

```lua
GetCurrentBattlegroundShutdownTimer()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeLeftMS | integer:nilable | The time remaining in milliseconds until the battleground shuts down, or nil if not applicable. |

## Example

```lua
local shutdownTimer = GetCurrentBattlegroundShutdownTimer()

+++
title = "GetPendingResurrectInfo"
api_version = "101051"
category = "General"
+++

# GetPendingResurrectInfo

Returns information about a pending resurrection request, including the requester's name, the time remaining to accept the request, and the requester's display name.

## Signature

```lua
GetPendingResurrectInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| casterName | string | The character name of the player who sent the resurrection request. |
| timeLeft | integer | The remaining time in milliseconds to accept the resurrection request. |
| casterDisplayName | string | The display name of the player who sent the resurrection request. |

## Example

```lua
local resurrectRequesterCharacterName, timeLeftToAcceptMs, resurrectRequesterDisplayName = GetPendingResurrectInfo()

+++
title = "GetInteractionKeepId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetInteractionKeepId

Returns the ID of the keep the player is currently interacting with.

## Signature

```lua
GetInteractionKeepId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep the player is currently interacting with. |

## Example

```lua
local keepId = GetInteractionKeepId()
ZO_WorldMap_ShowKeepOnMap(keepId)

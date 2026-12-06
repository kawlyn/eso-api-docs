+++
title = "GetTributePlayerPerspectiveResource"
api_version = "101051"
category = "General"
+++

# GetTributePlayerPerspectiveResource

Retrieves the current amount of a specific Tribute resource for a specified player perspective.

## Signature

```lua
GetTributePlayerPerspectiveResource(playerPerspective, resource)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| playerPerspective | TributePlayerPerspective | The perspective of the player to query. |
| resource | TributeResource | The type of resource to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer | The current amount of the specified resource. |

## Example

```lua
local prestige = GetTributePlayerPerspectiveResource(TRIBUTE_PLAYER_PERSPECTIVE_SELF, TRIBUTE_RESOURCE_PRESTIGE)

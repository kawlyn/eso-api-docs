+++
title = "GetKeepFastTravelInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetKeepFastTravelInteraction

Returns the ID of the keep the player is currently interacting with for fast travel.

## Signature

```lua
GetKeepFastTravelInteraction()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startKeepId | integer:nilable | The ID of the keep the player is currently interacting with for fast travel. |

## Example

```lua
local startKeepId = GetKeepFastTravelInteraction()
if startKeepId then
    -- Player is interacting with a keep for fast travel
end

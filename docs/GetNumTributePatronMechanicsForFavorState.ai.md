+++
title = "GetNumTributePatronMechanicsForFavorState"
api_version = "101051"
category = "General"
+++

# GetNumTributePatronMechanicsForFavorState

Returns the number of mechanics for a specific patron and favor state.

## Signature

```lua
GetNumTributePatronMechanicsForFavorState(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMechanics | integer | The number of mechanics. |

## Example

```lua
local numMechanics = GetNumTributePatronMechanicsForFavorState(patronId, favorState)

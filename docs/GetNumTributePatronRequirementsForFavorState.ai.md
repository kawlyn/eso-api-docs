+++
title = "GetNumTributePatronRequirementsForFavorState"
api_version = "101051"
category = "General"
+++

# GetNumTributePatronRequirementsForFavorState

Returns the number of requirements for a specific patron and favor state.

## Signature

```lua
GetNumTributePatronRequirementsForFavorState(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRequirements | integer | The number of requirements for the specified patron and favor state. |

## Example

```lua
local numRequirements = GetNumTributePatronRequirementsForFavorState(patronId, TRIBUTE_PATRON_FAVOR_STATE_CURRENT)

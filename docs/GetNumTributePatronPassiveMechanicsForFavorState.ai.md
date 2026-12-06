+++
title = "GetNumTributePatronPassiveMechanicsForFavorState"
api_version = "101051"
category = "General"
+++

# GetNumTributePatronPassiveMechanicsForFavorState

Returns the number of passive mechanics for a specific patron and favor state.

## Signature

```lua
GetNumTributePatronPassiveMechanicsForFavorState(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | None |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPassiveMechanics | integer | None |

## Example

```lua
local patronId = 1
local favorState = TRIBUTE_PATRON_PERSPECTIVE_FAVOR_STATE_CURRENT
local numMechanics = GetNumTributePatronPassiveMechanicsForFavorState(patronId, favorState)

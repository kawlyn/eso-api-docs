+++
title = "RequestTributeClubData"
api_version = "101051"
category = "General"
+++

# RequestTributeClubData

Requests tribute club data and returns the player initialization state.

## Signature

```lua
RequestTributeClubData()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| state | TributePlayerInitializationState | The player initialization state of the tribute club. |

## Example

```lua
if RequestTributeClubData() == TRIBUTE_PLAYER_INITIALIZATION_STATE_SUCCESS then
    -- Handle success
end

+++
title = "DoesTributePatronSkipNeutralFavorState"
api_version = "101051"
category = "General"
+++

# DoesTributePatronSkipNeutralFavorState

Checks whether a specific patron skips the neutral favor state.

## Signature

```lua
DoesTributePatronSkipNeutralFavorState(patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesSkipNeutral | bool | `true` if the patron skips neutral favor, otherwise `false`. |

## Example

```lua
local patronId = 12345
local doesSkipNeutral = DoesTributePatronSkipNeutralFavorState(patronId)

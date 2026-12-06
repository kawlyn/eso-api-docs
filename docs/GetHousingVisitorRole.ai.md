+++
title = "GetHousingVisitorRole"
api_version = "101051"
category = "General"
+++

# GetHousingVisitorRole

Returns the role of the player currently viewing the house in the housing editor.

## Signature

```lua
GetHousingVisitorRole()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| role | HousingVisitorRole | The role of the player currently viewing the house. |

## Example

```lua
local currentVisitorRole = GetHousingVisitorRole()

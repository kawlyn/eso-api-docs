+++
title = "GetTributePatronRequirementsText"
api_version = "101051"
category = "General"
+++

# GetTributePatronRequirementsText

Returns the text describing the requirements for a specific patron and favor state.

## Signature

```lua
GetTributePatronRequirementsText(integer patronId, TributePatronPerspectiveFavorState favorState)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | TributePatronPerspectiveFavorState | The favor state to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requirementsText | string | The text describing the requirements. |

## Example

```lua
local requirementsText = GetTributePatronRequirementsText(patronId, favorState)

+++
title = "GetNumAntiquitiesRecovered"
api_version = "101051"
category = "General"
+++

# GetNumAntiquitiesRecovered

Returns the number of recovered items for the specified antiquity.

## Signature

```lua
GetNumAntiquitiesRecovered(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRecovered | integer | The number of recovered items. |

## Example

```lua
local numRecovered = GetNumAntiquitiesRecovered(antiquityId)

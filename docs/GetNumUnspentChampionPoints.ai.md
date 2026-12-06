+++
title = "GetNumUnspentChampionPoints"
api_version = "101051"
category = "General"
+++

# GetNumUnspentChampionPoints

Returns the number of unspent champion points for a specific discipline.

## Signature

```lua
GetNumUnspentChampionPoints(*integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnspentPoints | integer | The number of unspent points for the specified discipline. |

## Example

```lua
local unspent = GetNumUnspentChampionPoints(1)

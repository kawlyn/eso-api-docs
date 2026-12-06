+++
title = "AreUnitsCurrentlyAllied"
api_version = "101051"
category = "General"
+++

# AreUnitsCurrentlyAllied

Returns whether two units are currently allied.

## Signature

```lua
AreUnitsCurrentlyAllied(string unitTag1, string unitTag2)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag1 | string | The first unit tag to check. |
| unitTag2 | string | The second unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allied | bool | True if the units are allied, false otherwise. |

## Example

```lua
local isAllied = AreUnitsCurrentlyAllied("player", "reticleover")

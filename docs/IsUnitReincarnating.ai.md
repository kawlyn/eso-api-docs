+++
title = "IsUnitReincarnating"
api_version = "101051"
category = "General"
+++

# IsUnitReincarnating

Checks whether the specified unit is currently reincarnating.

## Signature

```lua
IsUnitReincarnating(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReincarnating | bool | True if the unit is reincarnating, false otherwise. |

## Example

```lua
local isReincarnating = IsUnitReincarnating("player")

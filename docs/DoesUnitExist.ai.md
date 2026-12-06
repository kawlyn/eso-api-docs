+++
title = "DoesUnitExist"
api_version = "101051"
category = "General"
+++

# DoesUnitExist

Checks if a unit tag corresponds to a valid unit.

## Signature

```lua
DoesUnitExist(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| exists | bool | True if the unit exists, false otherwise. |

## Example

```lua
if DoesUnitExist("companion") then
    print("Companion is present.")
end

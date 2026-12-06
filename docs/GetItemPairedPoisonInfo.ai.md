+++
title = "GetItemPairedPoisonInfo"
api_version = "101051"
category = "General"
+++

# GetItemPairedPoisonInfo

Retrieves information about a poison paired with an item in a specific equipment slot.

## Signature

```lua
GetItemPairedPoisonInfo(equipSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | [EquipSlot] | The equipment slot to check for a paired poison. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPoison | bool | True if a poison is paired with the item. |
| poisonCount | integer | The number of poison charges or instances. |
| poisonHeader | string | The localized header string for the poison section. |
| poisonItemLink | string | The item link of the poison. |

## Example

```lua
local hasPoison, poisonCount, poisonHeader, poisonItemLink = GetItemPairedPoisonInfo(equipSlot)

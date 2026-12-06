+++
title = "GetItemLinkSiegeMaxHP"
api_version = "101051"
category = "General"
+++

# GetItemLinkSiegeMaxHP

Returns the maximum health value of a siege item link.

## Signature

```lua
GetItemLinkSiegeMaxHP(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | Siege item link |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxHP | integer | Maximum health value |

## Example

```lua
local maxHP = GetItemLinkSiegeMaxHP(itemLink)

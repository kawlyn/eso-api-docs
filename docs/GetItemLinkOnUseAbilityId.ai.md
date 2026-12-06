+++
title = "GetItemLinkOnUseAbilityId"
api_version = "101051"
category = "General"
+++

# GetItemLinkOnUseAbilityId

Retrieves the ability ID associated with the use effect of the specified item link.

## Signature

```lua
GetItemLinkOnUseAbilityId(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID. |

## Example

```lua
local abilityId = GetItemLinkOnUseAbilityId(itemLink)

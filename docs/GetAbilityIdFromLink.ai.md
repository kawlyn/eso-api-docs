+++
title = "GetAbilityIdFromLink"
api_version = "101051"
category = "General"
+++

# GetAbilityIdFromLink

Parses an ability link string to retrieve the associated ability ID.

## Signature

```lua
GetAbilityIdFromLink(*string* _link_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The ability link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID associated with the link. |

## Example

```lua
local abilityId = GetAbilityIdFromLink(link)

+++
title = "StringToId64"
api_version = "101051"
category = "General"
+++

# StringToId64

Converts a string identifier to an id64 value.

## Signature

```lua
StringToId64(*string* _stringId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| stringId | string | The string identifier to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | id64 | The converted id64 value. |

## Example

```lua
local campaignKey = StringToId64("CampaignName")

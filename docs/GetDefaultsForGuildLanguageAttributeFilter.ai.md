+++
title = "GetDefaultsForGuildLanguageAttributeFilter"
api_version = "101051"
category = "Guilds"
+++

# GetDefaultsForGuildLanguageAttributeFilter

Returns a set of default language attribute values for guild filters.

## Signature

```lua
GetDefaultsForGuildLanguageAttributeFilter()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| language | GuildLanguageAttributeValue | The default language attribute values for guild filters. |

## Example

```lua
local IS_LANGUAGE_ATTRIBUTE_FILTER_DEFAULT = ZO_CreateSetFromArguments(GetDefaultsForGuildLanguageAttributeFilter())

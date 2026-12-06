+++
title = "GetGuildSizeAttributeRangeValues"
api_version = "101051"
category = "Guilds"
+++

# GetGuildSizeAttributeRangeValues

Returns the minimum and maximum member counts associated with a specific guild size attribute value.

## Signature

```lua
GetGuildSizeAttributeRangeValues(size)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| size | GuildSizeAttributeValue | The specific guild size attribute value to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minSize | integer | The minimum member count for the specified size attribute. |
| maxSize | integer | The maximum member count for the specified size attribute. |

## Example

```lua
for i = GUILD_SIZE_ATTRIBUTE_VALUE_ITERATION_BEGIN, GUILD_SIZE_ATTRIBUTE_VALUE_ITERATION_END do
    local min, max = GetGuildSizeAttributeRangeValues(i)
    print(zo_strformat(SI_GUILD_BROWSER_GUILD_LIST_SIZE_DROPDOWN_ENTRY_TEXT, min, max))
end

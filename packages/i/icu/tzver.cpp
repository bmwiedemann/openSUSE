/* Use this helper for updating the bundled() line in the .spec */
#include <iostream>
#include <unicode/timezone.h>
#include <unicode/utypes.h>
int main()
{
	UErrorCode status = U_ZERO_ERROR;
	auto version = icu::TimeZone::getTZDataVersion(status);
	if (U_SUCCESS(status))
		std::cout << version << std::endl;
	return 0;
}

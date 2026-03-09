function validateTextOnly(input) {
    const value = input.value;
    const textOnlyPattern = /^[\u3040-\u30FF\u4E00-\u9FFFa-zA-Zａ-ｚＡ-Ｚ\s]*$/;

    console.log(`[Text Validation] 入力値: "${value}"`);
    console.log(`[Text Validation] 判定結果: ${textOnlyPattern.test(value)}`);

    if (value !== "" && !textOnlyPattern.test(value)) {
        alert("文字のみを入力してください（数字や記号は使えません）");
        input.value = "";
    }
}

function validateTextAndNumber(input) {
    const value = input.value;
    const textNumberPattern = /^[\u3040-\u30FF\u4E00-\u9FFFa-zA-Zａ-ｚＡ-Ｚ0-9０-９\s]*$/;

    console.log(`[Text+Number Validation] 入力値: "${value}"`);
    console.log(`[Text+Number Validation] 判定結果: ${textNumberPattern.test(value)}`);

    if (value !== "" && !textNumberPattern.test(value)) {
        alert("文字と数字のみを入力してください（記号は使えません）");
        input.value = "";
    }
}

// 数字のみ（整数）
function validateNumberOnly(input) {
    const value = input.value;
    const numberPattern = /^[0-9]+$/;

    console.log(`[Number Validation] 入力値: "${value}"`);

    if (value !== "" && !numberPattern.test(value)) {
        alert("数字のみを入力してください");
        input.value = "";
    }
}